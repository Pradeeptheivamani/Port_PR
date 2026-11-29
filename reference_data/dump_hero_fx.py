import re

with open('reference_data/nothin_main_bundle.js', 'r', encoding='utf-8') as f:
    bundle = f.read()

# Let's find class cA and its methods
pos = bundle.find('class cA')
if pos != -1:
    print("=== CLASS cA (len 3000) ===")
    print(bundle[pos:pos+3000])

# Let's find function tf()
pos_tf = bundle.find('function tf()')
if pos_tf != -1:
    print("\n=== FUNCTION tf() (len 1500) ===")
    print(bundle[pos_tf:pos_tf+1500])
