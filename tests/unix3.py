import os,socket,subprocess,sys,time,struct,zlib
img,out,CMD,BOOT=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
os.makedirs(out,exist_ok=True)
sock=out+"/mon.sock";ser=out+"/serial.log"
for f in (sock,ser):
    if os.path.exists(f): os.remove(f)
a=["/opt/local/bin/qemu-system-x86_64","-m","4096","-smp","1","-machine","q35","-accel","hvf","-cpu","host",
"-drive","if=pflash,format=raw,readonly=on,file=/opt/local/share/qemu/edk2-x86_64-code.fd",
"-drive","file=%s,format=raw,if=ide"%img,"-device","qemu-xhci","-device","usb-kbd","-device","usb-mouse",
"-netdev","user,id=n0","-device","virtio-net-pci,netdev=n0","-vga","std","-display","none","-serial","file:"+ser,"-monitor","unix:%s,server,nowait"%sock]
p=subprocess.Popen(a,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def mon(c,d=0.3):
    s=socket.socket(socket.AF_UNIX)
    for _ in range(20):
        try: s.connect(sock);break
        except Exception: time.sleep(0.5)
    s.settimeout(2)
    try:s.recv(4096)
    except Exception:pass
    s.sendall((c+"\n").encode());time.sleep(d);s.close()
def png(n):
    mon("screendump %s/%s.ppm"%(out,n),1.5)
    d=open("%s/%s.ppm"%(out,n),"rb").read();parts=d.split(b"\n",3);w,h=map(int,parts[1].split());pix=parts[3]
    raw=b"".join(b"\x00"+pix[y*w*3:(y+1)*w*3] for y in range(h))
    def ch(t,x):
        c=struct.pack(">I",len(x))+t+x;return c+struct.pack(">I",zlib.crc32(t+x)&0xffffffff)
    open("%s/%s.png"%(out,n),"wb").write(b"\x89PNG\r\n\x1a\n"+ch(b"IHDR",struct.pack(">IIBBBBB",w,h,8,2,0,0,0))+ch(b"IDAT",zlib.compress(raw,6))+ch(b"IEND",b""))
K={" ":"spc","-":"minus",".":"dot","/":"slash","=":"equal","$":"shift-4","?":"shift-slash","_":"shift-minus","(":"shift-9",")":"shift-0",",":"comma"}
def typ(t):
    for ch in t:
        mon("sendkey "+K.get(ch,ch.lower() if ch.isalnum() else "spc"),0.2)
    mon("sendkey ret",0.5)
try:
    time.sleep(150)
    mon("sendkey ret",0.5); time.sleep(5)
    typ(CMD); time.sleep(20)
    typ("boot"); time.sleep(8); png("v1")
    typ("hp(0,0)unix"); time.sleep(15); png("v2")
    mon("sendkey ctrl-d",0.5); time.sleep(25); png("v3")
    typ("root"); time.sleep(5); typ("root"); time.sleep(8)
    typ("ls"); time.sleep(8); png("v4")
finally:
    p.terminate()
