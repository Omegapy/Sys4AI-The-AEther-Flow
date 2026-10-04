from pathlib import Path
root=Path.cwd(); src=root/'Verification/aether-initialization/qualification-bootstrap/reference-mathematics'; dst=root/'tools/physics'
for name in ('build.py','run_confined.py','validate_delivery.py'):
 s=(src/name).read_text().replace('tools/mathematics/','tools/physics/').replace('control_records/mathematics/','control_records/physics/').replace('Verification/mathematics-initialization','Verification/aether-initialization').replace('mathematical_review_refs','scientific_review_refs').replace('mathematical_status','scientific_status').replace('mathematics delivery','physics delivery')
 (dst/name).write_text(s)
p=dst/'run_confined.py';s=p.read_text()
a=s.index('ROOT = Path('); b=s.index('POLL_SECONDS =',a)
s=s[:a]+'''from source_records import ROOT, local_path, admitted_scope, retained_scope

PROFILE = ROOT / 'control_records/physics/tool-profile.json'
# Requested ceilings for this corpus; production observations qualify sufficiency.
# Every child is additionally bounded by RLIMIT_FSIZE and a cumulative deadline.
MAXIMA = {'engine_passes': 6, 'bibliography_passes': 2, 'total_seconds': 180,
          'observed_rss_bytes': 2 << 30, 'staging_output_bytes': 256 << 20}
'''+s[b:]
a=s.index('def local_path(');b=s.index('def rss_bytes(',a);s=s[:a]+s[b:]
a=s.index('def _scope_from_record(');b=s.index('class Session:',a);s=s[:a]+s[b:]
s=s.replace("json.loads(local_path(ROOT / 'control_records/physics/tool-profile.json', regular=True).read_text())","json.loads(local_path(PROFILE, regular=True).read_text())")
s=s.replace("self.output_root = admitted_scope(self.binding) if self.binding is not None else (WORK if qualification else ROOT / 'build/mathematics')","if self.binding is None:\n            raise ConfinementError('current_binding_required')\n        self.output_root = admitted_scope(self.binding)")
s=s.replace("self.passes = 0","self.passes = 0\n        self.bibliography_passes = 0")
s=s.replace("self.profile['status'] != 'qualified'","(self.profile['status'] != 'boundary_qualified' or not self.profile['dependencies_ready'])")
s=s.replace('MATH_CONFINEMENT_UNQUALIFIED','PHYSICS_CONFINEMENT_OR_DEPENDENCIES_UNQUALIFIED')
s=s.replace("'bibtex'", "'biber'")
s=s.replace("        cache_probe = None\n        cache_root = cwd / 'tex-cache'", "        cache_probe = None")
a=s.index("        if tool == 'tex_engine':\n            for relative");b=s.index('        if not writes',a);s=s[:a]+s[b:]
s=s.replace("arguments = ['--no-shell-escape', '--fmt=lualatex',", "arguments = ['--no-shell-escape', '--fmt=pdflatex',")
s=s.replace("        if tool == 'python':\n            arguments", "        if tool == 'biber':\n            if self.bibliography_passes >= self.limits['bibliography_passes']:\n                return {'status': 'bibliography_pass_limit', 'executed': False}\n            self.bibliography_passes += 1\n            arguments = ['--noconf', '--nolog', *arguments] if False else ['--noconf', *arguments]\n        if tool == 'python':\n            arguments")
a=s.index('        runtime_roots = ');b=s.index("        policy = ",a)
s=s[:a]+"        runtime_roots = [Path(p) for p in self.profile['runtime_read_roots']]\n"+s[b:]
a=s.index('        if cache_probe is not None:\n            policy');b=s.index('        empty =',a);s=s[:a]+s[b:]
s=s.replace("str(runtime_roots[2]) + ':' + str(runtime_roots[2] / 'texmf-dist/web2c')", "self.profile['tex_root'] + ':' + self.profile['tex_root'] + '/texmf-dist/web2c'").replace("str(runtime_roots[2] / 'texmf-var')", "self.profile['tex_root'] + '/texmf-var'")
s=s.replace("        if cache_probe is not None:\n            env['TEXMFCACHE'] = str(cache_root)","        env['DYLD_FALLBACK_LIBRARY_PATH'] = self.profile['poppler_root'] + '/lib'\n        if tool == 'biber':\n            cache = self.profile.get('biber_cache')\n            if not cache:\n                raise ConfinementError('biber_cache_not_prepared')\n            env['PAR_TEMP'] = cache['path']\n            for row in cache['files']:\n                if digest(row['path']) != row['sha256']:\n                    raise ConfinementError('biber_cache_changed')\n                policy += '(allow file-read* (literal ' + json.dumps(row['path']) + '))'")
s=s.replace("'lualatex' + str(process.pid)","'pdflatex' + str(process.pid)").replace("'lualatex' + str(os.getpid())","'pdflatex' + str(os.getpid())")
s=s.replace("(WORK / ('process-launch-'", "(self.output_root / ('process-launch-'")
s=s.replace("'engine_passes': self.passes, 'per_output_file_bytes': per_file,", "'engine_passes': self.passes, 'bibliography_passes': self.bibliography_passes, 'per_output_file_bytes': per_file,")
s=s.replace("arguments = ['--noconf', '--nolog', *arguments] if False else ['--noconf', *arguments]", "arguments = ['--noconf', *arguments]")
p.write_text(s)
