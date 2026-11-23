# Reading the assigned PDFs

Use the installed PyMuPDF module in the project environment for the exact
PDFs in your assigned packet. First check the PDF Ref against your fit and
its declared digest. The local parser is available from
`.venv/bin/python -B` with `import pymupdf`. Open that exact path with
`pymupdf.open(path)`, read a page with `page.get_text("text")`, and inspect
the actual PDF rendering with `page.get_pixmap()` when the spatial order of
an equation, label, or figure matters. Save any new previews inside your
own bound work root. Follow the printed guide and part filenames in the
order declared in the packet.
