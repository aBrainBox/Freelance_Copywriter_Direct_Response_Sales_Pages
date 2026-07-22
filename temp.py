import os, glob

dir_path = r'c:\Users\Shalani A\Documents\Shalan\Client Projects(JUNE)\Freelance Copywriter (Direct Response & Sales Pages)'

for filepath in glob.glob(os.path.join(dir_path, '*.html')):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    old_block = """          <div class="header-controls">
            <a href="contact.html" class="btn btn-premium btn-sm">Book a Call</a>
            <button id="themeToggle" class="theme-toggle" aria-label="Toggle Theme">☀️</button>
            <button id="rtlToggle" class="rtl-toggle" aria-label="Toggle RTL">⇄</button>
          </div>"""
    
    new_block = """          <div class="header-controls">
            <button id="themeToggle" class="theme-toggle" aria-label="Toggle Theme">☀️</button>
            <button id="rtlToggle" class="rtl-toggle" aria-label="Toggle RTL">⇄</button>
            <a href="contact.html" class="btn btn-premium btn-sm">Book a Call</a>
          </div>"""
    
    if old_block in content:
        content = content.replace(old_block, new_block)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {os.path.basename(filepath)}")
