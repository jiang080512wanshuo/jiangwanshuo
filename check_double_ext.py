import hashlib,sys
from pathlib import Path
p=Path(sys.argv[1]);s=[x.lower() for x in p.suffixes]
r=len(s)>1 and s[-1] in ".exe .bat .cmd .scr .ps1".split() and s[-2] in ".pdf .doc .docx .jpg .png .txt".split()
print(p.name)
print(hashlib.sha256(p.read_bytes()).hexdigest())
print("疑似双扩展名伪装" if r else "未发现明显风险")
