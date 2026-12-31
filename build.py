# Builds the app from src/app.html:
#   dist/      -> the files to upload to your web host (index.html + everything in public/)
#   preview/   -> grocery-preview.html, a demo version with sample items
# Run:  python3 build.py
import os, shutil
os.chdir(os.path.dirname(os.path.abspath(__file__)))
shutil.rmtree('dist', ignore_errors=True); os.makedirs('dist'); os.makedirs('preview', exist_ok=True)
for f in os.listdir('public'): shutil.copy(os.path.join('public', f), 'dist')
s=open('src/app.html').read()
head,body=s.split('</style>',1)
head+='</style>'
open('dist/index.html','w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#1f7a3a">
<meta name="mobile-web-app-capable" content="yes">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="icon-192.png">
{head}
</head>
<body>
{body}
</body>
</html>
''')
open('preview/grocery-preview.html','w').write(s.replace('<script>\n{','<script>window.GROCERY_DEMO=true;</script>\n<script>\n{',1))
