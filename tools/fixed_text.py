"""Revision-pinned executable text literals and Azahar icon metadata."""
from ru import *
from pyctr.type.exefs import ExeFSReader
CODE_HASH='4f9a69319e6596f9955ebaf2bbcb2fcc3056f6fb56c04a35332f3122dd484300'
def generate():
    e=ExeFSReader(SubsectionIO(f,0x4000+22*512,3970*512))
    e.decompress_code()
    code=e.open('.code-decompressed').read()
    assert hashlib.sha256(code).hexdigest()==CODE_HASH
    edits=[]
    def replace(offset,units,text):
        b=text.encode('utf-16le')
        was=code[offset:offset+units*2]
        assert len(b)<len(was) and was.endswith(bytes(2)) and not was.decode('utf-16le').rstrip('\0').count('\0')
        assert jp.search(was.decode('utf-16le')) and text.isascii()
        edits.append((offset,b.ljust(len(was),b'\0')))
    for i in (0xd8350,0xd84a8):replace(i,6,'or\n')
    for i,t in enumerate(['Defeat all foes',' defeated','All reach goal','Reach the goal',' reaches goal','Defend the area','Party wiped out','Any ally down',' falls','Area breached','Ally falls off']):
        replace(0x1f392e+32*i,16,t)
    for i,t in enumerate(['Off','On','Story','Free','Gigant','Arena']):
        replace(0x1f42b0+64*i,32,t)
    # Battle Book only. Keep the original 31-cell texture and 9 lines.
    # 45 UTF-16 units including NUL for splitting. The row allocation
    # also has to hold the 4-unit color prefix and the trailing NUL.
    for offset,old,new in [(0x153530,0xe3a0101f,0xe3a0102d),
                           (0x153920,0xe3a0601f,0xe3a06031)]:
        assert u(code,offset)==old
        edits.append((offset,struct.pack('<I',new)))
    ips=b'PATCH'+b''.join(addr.to_bytes(3,'big')+len(b).to_bytes(2,'big')+b for addr,b in edits)+b'EOF'
    # Read the IPS back and confirm the modified range of each record.
    check=bytearray(code)
    p=5
    for offset,b in edits:
        addr=int.from_bytes(ips[p:p+3],'big')
        length=int.from_bytes(ips[p+3:p+5],'big')
        assert (addr,length)==(offset,len(b))
        check[addr:addr+length]=ips[p+5:p+5+length]
        assert check[offset:offset+len(b)]==b
        p+=5+length
    assert ips[p:]==b'EOF' and len(check)==len(code)
    yield 'code.ips',ips
    orig=e.open('icon').read()
    icon=bytearray(orig)
    assert icon[:4]==b'SMDH' and len(icon)==0x36c0
    for language in (0,1):
        start=8+language*512
        for pos,size,t in [(0,128,'TOW Reve Unitia'),(128,256,'Tales of the World\nReve Unitia'),(384,128,'BANDAI NAMCO Games Inc.')]:
            n=start+pos
            icon[n:n+size]=t.encode('utf-16le').ljust(size,b'\0')
            assert icon[n:n+size].decode('utf-16le').rstrip('\0')==t
    assert icon[1032:]==orig[1032:]
    yield 'exefs/icon.bin',bytes(icon)
if __name__=='__main__':
    for name,b in generate():print(name,len(b))
