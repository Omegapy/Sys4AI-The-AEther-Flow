"""Retained file identity helpers for Curator log access and integration checks."""
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import stat
import unicodedata

from curator_policy import PolicyError, require


def canonical_root(path):
    p = Path(path)
    require(p.is_absolute(), 'root', 'Root must be absolute.')
    resolved = p.resolve(strict=True)
    require(resolved.is_dir(), 'root', 'Root must be a directory.')
    return resolved


@contextmanager
def parent_descriptor(root, relative):
    root = canonical_root(root); p = Path(relative)
    require(not p.is_absolute() and p.parts and '..' not in p.parts and str(p) == relative,
            'path', 'Expected normalized relative path.')
    descriptor = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        for part in p.parts[:-1]:
            actual = os.listdir(descriptor)
            matches = [n for n in actual if unicodedata.normalize('NFC', n).casefold() == unicodedata.normalize('NFC', part).casefold()]
            require(matches == [part], 'alias', 'Directory spelling or normalization is ambiguous.')
            child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=descriptor)
            os.close(descriptor); descriptor = child
        matches = [n for n in os.listdir(descriptor) if unicodedata.normalize('NFC', n).casefold() == unicodedata.normalize('NFC', p.name).casefold()]
        require(matches in ([], [p.name]), 'alias', 'File spelling or normalization is ambiguous.')
        yield descriptor, p.name
    finally:
        os.close(descriptor)


def file_snapshot(root, relative, max_bytes=25000000):
    with parent_descriptor(root, relative) as (parent, name):
        try:fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
        except OSError as exc:
            raise PolicyError('file_open_held','File is unavailable or became an unsafe alias before its no-follow open.') from exc
        try:
            before = os.fstat(fd)
            require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1 and before.st_size <= max_bytes,
                    'unsafe_file', 'Expected bounded single-link regular file.')
            hasher = hashlib.sha256(); size = 0
            while True:
                data = os.read(fd, min(65536, max_bytes + 1 - size))
                if not data: break
                hasher.update(data); size += len(data)
                require(size <= max_bytes, 'file_limit', 'File grew beyond bound.')
            after = os.fstat(fd); current = os.stat(name, dir_fd=parent, follow_symlinks=False)
            identity = lambda s: (s.st_dev, s.st_ino, s.st_mode, s.st_nlink, s.st_size, s.st_mtime_ns)
            require(identity(before) == identity(after) == identity(current), 'file_changed', 'File identity changed during read.')
            return {'path': relative, 'sha256': hasher.hexdigest(),
                    'device': after.st_dev, 'inode': after.st_ino, 'size': size, 'mode': stat.S_IMODE(after.st_mode)}
        finally:
            os.close(fd)


NATIVE_HEADER_BYTES=131072


def read_native_header(stream,actor):
    """Read only one bounded first JSONL record from this already checked descriptor."""
    first=stream.readline(NATIVE_HEADER_BYTES+1)
    require(len(first)<=NATIVE_HEADER_BYTES and first.endswith(b'\n'),'native_storage_header',
            'Native header is incomplete or exceeds the first-record bound.')
    def pairs(values):
        result={}
        for key,value in values:
            require(key not in result,'native_storage_header','Duplicate native header key.');result[key]=value
        return result
    try:metadata=json.loads(first.decode('utf-8',errors='strict'),object_pairs_hook=pairs)
    except (ValueError,UnicodeError,RecursionError) as exc:raise PolicyError('native_storage_header','Native first record is not bounded UTF-8 JSON.') from exc
    require(type(metadata) is dict and metadata.get('type')=='session_meta' and type(metadata.get('payload')) is dict
            and metadata['payload'].get('id')==actor,'native_storage_unproven','Native header does not identify the admitted actor.')
    return {'header_sha256':hashlib.sha256(first).hexdigest(),'header_bytes':len(first),'hash_scope':'first_jsonl_record_including_newline'}
