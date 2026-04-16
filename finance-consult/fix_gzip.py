import os
import gzip

def check_and_decompress(filepath):
    try:
        # Check if file has gzip magic bytes (1f 8b)
        with open(filepath, 'rb') as f:
            magic = f.read(2)
            if magic == b'\x1f\x8b':
                is_gzipped = True
            else:
                return False
        
        if is_gzipped:
            with gzip.open(filepath, 'rb') as f:
                content = f.read()
            with open(filepath, 'wb') as f:
                f.write(content)
            print(f"Decompressed {filepath}")
            return True
    except Exception as e:
        print(f"Error on {filepath}: {e}")
    return False

js_dir = r"d:\CA\finance-consult\assets\js"
css_dir = r"d:\CA\finance-consult\assets\css"

for directory in [js_dir, css_dir]:
    if os.path.exists(directory):
        for root, dirs, files in os.walk(directory):
            for file in files:
                check_and_decompress(os.path.join(root, file))

# Wait, also HTML might be gzipped? The html was readable but maybe parts were not?
# HTML was definitely plain text because I did a string replace on them.

print("Check finished.")
