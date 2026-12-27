import subprocess,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse,Rectangle,FancyBboxPatch,Circle
H='digraph G{graph[dpi=200,fontname="Carlito",nodesep=0.3,ranksep=0.4];node[fontname="Carlito",fontsize=13,shape=box,style="filled",fillcolor="#EEF5F6",color="#1B3A57"];edge[fontname="Carlito",fontsize=11,color="#1B3A57"];'
def gv(n,body):
    subprocess.run(['dot','-Tpng','-o',f'dg/{n}.png'],input=(H+body+'}').encode(),check=True)
def q(s):return '"'+s+'"'
# context
gv('context','layout=neato;overlap=false;splines=true;S[label="SISTEM LAYANAN KKN TEMATIK\\n(Membangun Desa)",shape=box,penwidth=2,pos="0,0!",width=3,height=1];'+''.join(f'{i}[label="{l}",pos="{p}!"];' for i,l,p in [("M","Mahasiswa","-4.6,1.8"),("D","DPL","-4.8,0"),("P","Panitia/Admin KKN","-4.6,-1.8"),("K","Perangkat Desa","0,-2.4"),("A","SIAKAD\\n«sistem luar»","4.8,1.8"),("E","Layanan Email/WA\\n«sistem luar»","4.8,0"),("O","Object Storage\\n«layanan cloud»","4.8,-1.8")])+'M->S[label="daftar, lapor"];D->S[label="bimbing, nilai"];P->S[label="kelola, tempatkan"];K->S[label="konfirmasi kebutuhan"];S->A[label="verifikasi data akademik"];S->E[label="notifikasi"];S->O[label="simpan dokumen"];')
gv('utility','rankdir=LR;U[label="Utility"];'+''.join(f'{a}[label="{a}"];U->{a};{a}->{i}r;{i}r[label="{r}"];{i}[label="{s}",{"penwidth=3,fillcolor=\"#FFE9A8\"," if hh else ""}];{i}r->{i};' for a,i,r,s,hh in [("Performance","Q1","Waktu respons","QA-01 500 pengajuan serentak,\\np95 ≤ 3 s (H,H)",1),("Security","Q2","Kontrol akses","QA-02 akses tidak sah ditolak\\n100% dan tercatat (H,H)",1),("Reliability","Q3","Ketahanan unggah","QA-03 laporan tidak hilang saat\\nkoneksi putus (H,M)",0),("Maintainability","Q4","Modifiabilitas","QA-04 aturan penempatan baru\\n≤ 3 hari-orang (M,M)",0),("Availability","Q5","Pemulihan","QA-05 pulih ≤ 15 menit (H,M)",0)])+'L[shape=note,label="Legenda: (kepentingan bisnis, kesulitan teknis)\\nKotak kuning tebal = ASR utama"];')
# iterations
gv('it1','rankdir=TB;C[label="Web Client (responsif)"];subgraph cluster_a{label="Modular Monolith";P[label="Presentasi (Controller + View)"];B[label="Modul: Pendaftaran | Penempatan | Bimbingan | Laporan | Penilaian | Akun"];I[label="Infrastruktur (Repository, Adapter)"];}DB[label="Basis data relasional",shape=cylinder];C->P[label="HTTPS"];P->B->I->DB;')
gv('it2','rankdir=LR;U[label="Mahasiswa"];LB[label="Load balancer"];A[label="App instance x2\\nPendaftaran (stateless)"];DB[label="Database\\n(indeks, transaksi)",shape=cylinder];Q[label="Antrean job",shape=cds];W[label="Worker\\nverifikasi & notifikasi"];S[label="Penempatan\\n«Strategy»"];U->LB->A->DB;A->Q->W;A->S;S->DB;')
gv('it3','rankdir=LR;C[label="Klien"];G[label="Auth Middleware\\n(sesi/token, rate limit)"];R[label="RBAC Policy"];M[label="Modul domain"];L[label="Audit Log",shape=cylinder];AD[label="SIAKAD Adapter"];X[label="SIAKAD"];C->G->R->M;R->L[label="tolak/izinkan"];M->AD->X[label="HTTPS, timeout, retry"];')
gv('it4','rankdir=LR;C[label="Klien\\n(draft lokal)"];A[label="Modul Laporan"];O[label="Object Storage",shape=folder];DB[label="DB + replika/backup",shape=cylinder];H[label="Health check &\\nmonitoring"];C->A[label="unggah + Idempotency-Key"];A->O[label="berkas"];A->DB[label="metadata"];H->A[style=dashed];H->DB[style=dashed];')
gv('arch','rankdir=TB;subgraph cluster_c{label="Lapisan Klien";W[label="Browser mahasiswa / DPL / panitia / desa"];}subgraph cluster_a{label="Lapisan Aplikasi (Modular Monolith, MVC)";G[label="Auth + RBAC + Rate limit"];AK[label="Akun"];PD[label="Pendaftaran"];PN[label="Penempatan"];BM[label="Bimbingan"];LP[label="Laporan"];NL[label="Penilaian"];NT[label="Notifikasi (Worker)"];}subgraph cluster_d{label="Lapisan Data";DB[label="Database relasional",shape=cylinder];OS[label="Object storage",shape=folder];Q[label="Antrean job",shape=cds];}X[label="SIAKAD"];E[label="Email/WA"];W->G[label="HTTPS"];G->{AK PD PN BM LP NL};{PD PN BM LP NL AK}->DB;LP->OS;PD->Q->NT->E;PD->X[label="Adapter"];')
def cls(n,nodes,edges,rd="BT"):
    b=f'rankdir={rd};node[shape=record,fontsize=12];'
    for i,(t,a,o) in nodes.items():
        esc=lambda L:''.join(x.replace('<','\\<').replace('>','\\>')+'\\l' for x in L)
        b+=f'{i}[label="{{{t.replace("<","").replace(">","")}|{esc(a)}|{esc(o)}}}"];'
    gv(n,b+edges)
assoc=lambda a,b,l,m1="1",m2="*":f'{a}->{b}[dir=none,label="{l}",taillabel="{m1}",headlabel="{m2}",constraint=true];'
cls('class',{"Mhs":("Mahasiswa",["- stambuk: String","- sksLulus: int"],["+ daftar(p: Periode): Pendaftaran"]),
"Daf":("Pendaftaran",["- id: int","- status: StatusPendaftaran"],["+ ajukan(): void","+ verifikasi(): void","+ tolak(alasan): void"]),
"Pen":("Penempatan",["- tanggal: Date"],["+ tetapkan(): void"]),"Desa":("Desa",["- nama: String","- kuota: int"],["+ sisaKuota(): int"]),
"Dpl":("DPL",["- nidn: String"],["+ bimbing()","+ nilai()"]),"Lap":("LaporanKegiatan",["- tanggal: Date","- status: String"],["+ kirim()","+ setujui()"]),
"Nil":("Penilaian",["- skor: float"],["+ hitungNilaiAkhir(): float"])},
assoc("Mhs","Daf","mengajukan","1","0..*")+assoc("Daf","Pen","menghasilkan","1","0..1")+assoc("Desa","Pen","menampung","1","0..*")+assoc("Dpl","Pen","membimbing","1","0..*")+assoc("Pen","Lap","memiliki","1","0..*")+assoc("Pen","Nil","dinilai","1","0..1"),"TB")
dep='style=dashed,arrowhead=open'
real='style=dashed,arrowhead=onormal'
cls('p_state',{"C":("Pendaftaran",["- state: StatusState"],["+ ajukan()","+ verifikasi()","+ setState(s)"]),"I":("«interface» StatusState",[],["+ ajukan(c)","+ verifikasi(c)","+ tolak(c)"]),"A":("Draft",[],["+ ajukan(c)"]),"B":("Diajukan",[],["+ verifikasi(c)","+ tolak(c)"]),"D":("Terverifikasi",[],["+ tempatkan(c)"]),"E":("Ditolak",[],["+ ajukan(c)"])},
''.join(f'{x}->I[{real}];' for x in "ABDE")+'I->C[dir=back,arrowtail=odiamond];')
cls('p_strategy',{"C":("PenempatanService",["- strategi: StrategiPenempatan"],["+ proses(daftar, desa): List<Penempatan>"]),"I":("«interface» StrategiPenempatan",[],["+ tempatkan(daftar, desa): List<Penempatan>"]),"A":("StrategiKuotaMerata",[],["+ tempatkan(...)"]),"B":("StrategiKesesuaianProdi",[],["+ tempatkan(...)"]),"D":("StrategiManual",[],["+ tempatkan(...)"])},
''.join(f'{x}->I[{real}];' for x in "ABD")+'I->C[dir=back,arrowtail=odiamond];')
cls('p_observer',{"S":("EventPublisher",["- observers: List<Observer>"],["+ subscribe(o)","+ publish(e: Event)"]),"I":("«interface» Observer",[],["+ update(e: Event)"]),"A":("EmailNotifier",[],["+ update(e)"]),"B":("WhatsAppNotifier",[],["+ update(e)"]),"D":("AuditLogger",[],["+ update(e)"])},
''.join(f'{x}->I[{real}];' for x in "ABD")+'I->S[dir=back,arrowtail=odiamond,headlabel="*"];')
# component
gv('component','rankdir=LR;node[shape=component];UI[label="«component»\\nWeb UI"];A[label="«component»\\nAkun"];PD[label="«component»\\nPendaftaran"];PN[label="«component»\\nPenempatan"];L[label="«component»\\nLaporan"];N[label="«component»\\nPenilaian"];NT[label="«component»\\nNotifikasi"];AD[label="«component»\\nSIAKAD Adapter"];'+''.join(f'{i}[shape=ellipse,label="{i}",fontsize=11];' for i in ["IAuth","IPendaftaran","IPenempatan","ILaporan","IPenilaian","INotifikasi","IAkademik"])+''.join(f'{c}->{i}[arrowhead=none,label="provides"];' for c,i in [("A","IAuth"),("PD","IPendaftaran"),("PN","IPenempatan"),("L","ILaporan"),("N","IPenilaian"),("NT","INotifikasi"),("AD","IAkademik")])+''.join(f'{c}->{i}[{dep}];' for c,i in [("UI","IAuth"),("UI","IPendaftaran"),("UI","IPenempatan"),("UI","ILaporan"),("UI","IPenilaian"),("PD","IAkademik"),("PD","INotifikasi"),("PN","IPendaftaran"),("N","ILaporan"),("L","IPenempatan")]))
gv('package','rankdir=TB;node[shape=tab];P[label="presentation"];A[label="application (service)"];D[label="domain"];I[label="infrastructure"];S[label="shared (auth, log, event)"];'+f'P->A[{dep},label="«import»"];A->D[{dep}];I->D[{dep},label="implements"];A->S[{dep}];I->S[{dep}];')
gv('layer','rankdir=TB;node[width=4.5];A[label="Presentation Layer"];B[label="Application Layer"];C[label="Domain Layer"];D[label="Infrastructure Layer (implementasi interface domain)"];A->B->C;D->C[style=dashed,arrowhead=onormal];L[shape=note,width=2,label="Legenda: garis utuh = dependensi\\nputus-putus = realisasi"];')
gv('mvc','rankdir=LR;U[label="Pengguna",shape=ellipse];C[label="Controller"];M[label="Model / Service"];V[label="View"];U->C[label="request"];C->M[label="panggil"];C->V[label="pilih"];V->M[label="baca data",style=dashed];V->U[label="response"];')
gv('state','rankdir=TB;node[style="rounded,filled"];s[shape=circle,style=filled,fillcolor=black,label="",width=.2];f[shape=doublecircle,style=filled,fillcolor=black,label="",width=.15];D[label="Draft"];A[label="Diajukan"];V[label="Terverifikasi"];R[label="Ditolak"];P[label="Ditempatkan"];E[label="Selesai"];s->D;D->A[label="ajukan [berkas lengkap]"];A->V[label="verifikasi [syarat terpenuhi]"];A->R[label="tolak / catat alasan"];R->A[label="ajukanUlang [periode buka]"];V->P[label="tempatkan [kuota > 0] / kirim notifikasi"];P->E[label="nilaiAkhirDisahkan"];E->f;')
gv('deploy','rankdir=TB;node[shape=box3d];subgraph cluster_c{label="«device» Perangkat pengguna";B[label="«executionEnvironment» Browser"];}subgraph cluster_p{label="Cloud (PaaS), region Indonesia/terdekat";LB[label="«node» Load Balancer"];A[label="«executionEnvironment» App Container x2\\n«artifact» kkn-app"];W[label="«executionEnvironment» Worker\\n«artifact» kkn-worker"];DB[label="«node» Managed DB\\n«artifact» skema kkn"];O[label="«node» Object Storage\\n«artifact» berkas laporan"];}X[label="«node» Server SIAKAD"];B->LB[dir=none,label="HTTPS"];LB->A[dir=none,label="HTTP"];A->DB[dir=none,label="TCP/TLS"];W->DB[dir=none,label="TCP/TLS (tabel antrean)"];A->O[dir=none,label="HTTPS"];A->X[dir=none,label="HTTPS/REST"];')
# matplotlib helpers
def canvas(w,h):
    f,ax=plt.subplots(figsize=(w/10,h/10),dpi=200);ax.set_xlim(0,w);ax.set_ylim(0,h);ax.axis('off');return f,ax
def save(f,n):f.savefig(f'dg/{n}.png',bbox_inches='tight',pad_inches=.05);plt.close(f)
C='#1B3A57'
def txt(ax,x,y,s,fs=8,**k):ax.text(x,y,s,fontsize=fs,ha=k.pop('ha','center'),va=k.pop('va','center'),**k)
def line(ax,a,b,ls='-',ar=False):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='->' if ar else '-',ls=ls,color=C,lw=.8,shrinkA=0,shrinkB=0))
# use case
f,ax=canvas(80,66)
ax.add_patch(Rectangle((18,1),44,63,fill=False,ec=C));txt(ax,40,62,'Sistem Layanan KKN Tematik',9,weight='bold')
uc={'UC-01':('Daftar KKN',40,56),'UC-02':('Verifikasi pendaftaran',40,49),'UC-03':('Tempatkan peserta ke desa',40,42),'UC-04':('Kirim laporan kegiatan',40,35),'UC-05':('Bimbing & tinjau laporan',40,28),'UC-06':('Beri penilaian',40,21),'UC-07':('Autentikasi',40,13),'UC-08':('Cek data akademik',40,6)}
for k,(l,x,y) in uc.items():
    ax.add_patch(Ellipse((x,y),28,5.4,fc='#EEF5F6',ec=C));txt(ax,x,y,f'{k} {l}',7.5)
def stick(x,y,n):
    ax.add_patch(Circle((x,y+4),1.3,fill=False,ec=C))
    for a,b in [((x,y+2.7),(x,y-1)),((x-2,y+1.5),(x+2,y+1.5)),((x,y-1),(x-1.7,y-4)),((x,y-1),(x+1.7,y-4))]:line(ax,a,b)
    txt(ax,x,y-6,n,8)
ac={'M':(7,47,'Mahasiswa',['UC-01','UC-04']),'P':(7,20,'Panitia',['UC-02','UC-03']),'D':(73,28,'DPL',['UC-05','UC-06']),'S':(73,8,'SIAKAD',['UC-08'])}
for x,y,n,l in ac.values():
    stick(x,y,n)
    for u in l:
        ux,uy=uc[u][1],uc[u][2];line(ax,(x+(3 if x<40 else -3),y+1),(ux+(-14 if x<40 else 14),uy))
line(ax,(30,54),(29,14.5),'--',True);txt(ax,23,30,'«include»\n(UC-01 ke UC-07)',6.5)
line(ax,(50,46.8),(53,7.8),'--',True);txt(ax,57,15,'«include»\n(UC-02 ke UC-08)',6.5)
save(f,'usecase')
def seq(n,lifes,msgs,frame=None):
    W=len(lifes)*18;h=len(msgs)*5+14;f,ax=canvas(W,h)
    xs=[9+18*i for i in range(len(lifes))]
    for x,l in zip(xs,lifes):
        ax.add_patch(Rectangle((x-8,h-6),16,5,fc='#EEF5F6',ec=C));txt(ax,x,h-3.5,l,7.5);line(ax,(x,h-6),(x,1),'--')
    y=h-10
    for a,b,m,r in msgs:
        line(ax,(xs[a],y),(xs[b],y),'--' if r else '-',True);txt(ax,(xs[a]+xs[b])/2,y+1.4,m,7,bbox=dict(fc='white',ec='none',pad=.3));y-=5
    if frame:
        i,j,lab=frame;top=h-10-i*5+3.6;bot=h-10-j*5-2
        ax.add_patch(Rectangle((1,bot),W-2,top-bot,fill=False,ec='#B5651D'));txt(ax,2,top-1,lab,7,ha='left',color='#B5651D')
    save(f,n)
seq('sequence',[':Mahasiswa',':WebUI',':PendaftaranCtl',':SiakadAdapter',':Pendaftaran',':EventPublisher'],
[(0,1,'isi formulir & kirim',0),(1,2,'ajukan(data)',0),(2,3,'cekAkademik(stambuk)',0),(3,2,'dataAkademik / timeout',1),(2,4,'ajukan()',0),(4,2,'status = Diajukan',1),(2,5,'publish(PendaftaranDiajukan)',0),(2,1,'201 Diterima',1),(1,0,'tampilkan nomor daftar',1)],(4,8,'alt [data valid]   (else: 422 + alasan; timeout: status menunggu verifikasi manual)'))
def lanes(n,names,nodes,edges):
    W=len(names)*26;h=max(v[1] for v in nodes.values())*8+16;f,ax=canvas(W,h)
    for i,l in enumerate(names):
        ax.add_patch(Rectangle((i*26,0),26,h,fill=False,ec=C));txt(ax,i*26+13,h-3,l,9,weight='bold')
    P={}
    for k,(lane,row,lab,kind) in nodes.items():
        x=lane*26+13;y=h-9-row*8;P[k]=(x,y)
        if kind=='s':ax.add_patch(Circle((x,y),1.4,fc='black'))
        elif kind=='f':ax.add_patch(Circle((x,y),1.8,fill=False,ec='black'));ax.add_patch(Circle((x,y),1,fc='black'))
        elif kind=='d':ax.add_patch(plt.Polygon([(x,y+2.6),(x+4,y),(x,y-2.6),(x-4,y)],fc='#FFF4CC',ec=C));txt(ax,x+5,y+2.4,lab,6.5,ha='left')
        else:ax.add_patch(FancyBboxPatch((x-10,y-2.3),20,4.6,boxstyle='round,pad=0,rounding_size=2',fc='#EEF5F6',ec=C));txt(ax,x,y,lab,7)
    for a,b,g in edges:
        (x1,y1),(x2,y2)=P[a],P[b]
        if abs(x1-x2)<1:s,e=(x1,y1-2.5),(x2,y2+2.5)
        else:
            d=1 if x2>x1 else -1;s,e=(x1+d*(10 if nodes[a][3]=='a' else 4),y1),(x2-d*(10 if nodes[b][3]=='a' else 4),y2)
        line(ax,s,e,ar=True)
        if g:txt(ax,(s[0]+e[0])/2+1,(s[1]+e[1])/2+1,g,6.5,bbox=dict(fc='white',ec='none',pad=.2))
    save(f,n)
lanes('activity',['Mahasiswa','Sistem','Panitia'],{'s':(0,0,'','s'),'a':(0,1,'Isi & unggah berkas','a'),'b':(1,2,'Validasi berkas','a'),'d':(1,3,'lengkap?','d'),'c':(0,3,'Perbaiki berkas','a'),'e':(2,4,'Verifikasi syarat','a'),'g':(2,5,'memenuhi?','d'),'h':(1,6,'Catat status & notifikasi','a'),'f':(1,7,'','f')},
[('s','a',''),('a','b',''),('b','d',''),('d','c','[tidak]'),('c','b',''),('d','e','[ya]'),('e','g',''),('g','h','[ya/tidak]'),('h','f','')])

# ===== selaras repo kelompok =====
gv('context','layout=neato;splines=true;S[label="SISTEM LAYANAN KKN TEMATIK\\n(Assignment & Assessment)",penwidth=2,pos="0,0!",width=3,height=1];'+''.join(f'{i}[label="{l}",pos="{p}!"];' for i,l,p in [("M","Mahasiswa","-4.8,1.8"),("D","DPL","-4.8,0"),("P","Admin LPPM /\\nPanitia","-4.8,-1.8"),("K","Perangkat Desa","0,-2.4"),("L","Pimpinan","0,2.4"),("A","SIAKAD\\n«sistem luar»","4.8,1.4"),("E","Gateway Email/WA\\n«sistem luar»","4.8,-1.4")])+'M->S[label="daftar, laporan"];D->S[label="bimbingan, nilai"];P->S[label="verifikasi, penempatan"];K->S[label="konfirmasi, nilai"];S->L[label="rekap capaian"];S->A[label="ekspor nilai / data"];S->E[label="notifikasi"];')
gv('utility','rankdir=LR;U[label="Utility"];'+''.join(f'{i}c[label="{a}"];U->{i}c;{i}c->{i}[];{i}[label="{s}"{",penwidth=3,fillcolor=\"#FFE9A8\"" if h else ""}];' for a,i,s,h in [("Security","Q1","QA-01 akses tak sah ditolak 100%,\\ncek hak akses ≤ 2 s (H,M)",1),("Data Integrity","Q2","QA-02 data tervalidasi, tanpa duplikasi,\\nsimpan ≤ 3 s (H,H)",1),("Reliability","Q3","QA-03 ketersediaan ≥ 99,5%,\\npulih ≤ 30 menit (H,M)",1),("Performance","Q4","QA-04 95% halaman utama < 3 s\\npada 100 pengguna (H,M)",0),("Modifiability","Q5","QA-05 aturan berubah tanpa mengubah\\nmodul tak terkait (M,M)",0)])+'N[shape=note,label="Legenda: (prioritas, kesulitan)\\nKuning = karakteristik pendorong"];')
gv('it1','C[label="Klien Web/PWA"];subgraph cluster_a{label="Modular Monolith berlapis (satu unit deploy)";P[label="Presentation"];B[label="Application: Pendaftaran | Penempatan | Bimbingan |\\nLaporan | Penilaian | Notifikasi"];D[label="Domain"];I[label="Infrastructure"];}DB[label="PostgreSQL",shape=cylinder];C->P[label="HTTPS"];P->B->D->I->DB;')
gv('it2','rankdir=TB;C[label="Klien"];N[label="Nginx\\nTLS, rate limit"];A[label="Autentikasi"];R[label="RBAC + cek kepemilikan"];M[label="Modul domain"];L[label="audit_logs",shape=cylinder];C->N->A->R->M;R->L[label="catat penolakan"];')
gv('it3','rankdir=TB;S[label="Service (Penempatan / Penilaian)"];V[label="Validasi aturan domain"];T[label="Transaksi ACID"];DB[label="PostgreSQL\\nPK, FK, unique",shape=cylinder];L[label="audit_logs",shape=cylinder];S->V->T;T->DB;T->L[label="satu COMMIT"];')
gv('it4','rankdir=TB;C[label="PWA\\ndraf offline"];A[label="Aplikasi (2 instance)"];Q[label="Redis\\ncache + antrean",shape=cds];W[label="Worker"];DB[label="PostgreSQL",shape=cylinder];B[label="Backup terjadwal\\n(lokasi terpisah)",shape=folder];C->A[label="kirim ulang (kunci idempotensi)"];A->Q->W;A->DB;W->DB;DB->B;')
gv('arch','C[label="Klien Web/PWA (draf offline)"];N[label="Nginx: TLS, rate limit"];subgraph cluster_a{label="Backend: Modular Monolith berlapis";G[label="Presentation: REST Controller, Auth, RBAC"];AP[label="Application: Pendaftaran | Penempatan | Bimbingan |\\nLaporan | Penilaian | Notifikasi"];DM[label="Domain: entitas dan aturan"];IN[label="Infrastructure: Repository, SiakadAdapter, Sender"];}DB[label="PostgreSQL\\n+ audit_logs",shape=cylinder];R[label="Redis",shape=cds];W[label="Worker"];O[label="Object storage",shape=folder];X[label="SIAKAD (opsional)\\nGateway pesan"];C->N[label="HTTPS"];N->G->AP->DM->IN;IN->DB;IN->R;IN->O;IN->X;R->W;W->DB;')
cls('class',{"U":("User",["- id","- nama","- role"],[]),"Reg":("Registration",["- id","- sks","- status"],["+ ajukan()","+ verifikasi()"]),"V":("Village",["- nama","- kuota"],["+ sisaKuota()"]),"Pl":("Placement",["- status","- tanggal"],["+ setujui()"]),"G":("Group",["- nama"],[]),"Sup":("Supervision",["- tanggalTugas","- catatan"],[]),"Lb":("Logbook",["- kegiatan","- statusVerifikasi"],["+ kirim()","+ tinjau()"]),"As":("Assessment",["- nilai","- catatan"],[]),"F":("FinalGrade",["- nilaiAkhir","- huruf","- lockedAt"],["+ finalisasi()"]),"Au":("AuditLog",["- aktor","- aksi","- nilaiLama","- nilaiBaru","- waktu"],[])},
assoc("U","Reg","mendaftar","1","*")+assoc("Reg","Pl","ditempatkan","1","0..1")+assoc("V","Pl","menampung","1","*")+assoc("G","Pl","beranggota","1","*")+assoc("G","Sup","dibimbing","1","*")+assoc("Pl","Lb","memiliki","1","*")+assoc("Pl","As","dinilai","1","*")+assoc("As","F","direkap","*","1")+'F->Au[style=dashed,arrowhead=open,label="dicatat"];layout=neato;splines=true;'+''.join(f'{k}[pos="{p}!"];' for k,p in [('U','0,5'),('Reg','3,5'),('Pl','6,5'),('V','9,5'),('Sup','0,2.3'),('G','3,2.3'),('Lb','9,2.3'),('As','6,2.3'),('F','6,0'),('Au','9.5,0')]),"TB")
gv('component','rankdir=LR;node[shape=component];UI[label="«component»\\nWeb/PWA"];A[label="«component»\\nAkun"];PD[label="«component»\\nPendaftaran"];PN[label="«component»\\nPenempatan"];B[label="«component»\\nBimbingan"];L[label="«component»\\nLaporan"];N[label="«component»\\nPenilaian"];NT[label="«component»\\nNotifikasi"];AD[label="«component»\\nSiakadAdapter"];'+''.join(f'{i}[shape=ellipse,label="{i}",fontsize=11];' for i in ["IAuth","IPendaftaran","IPenempatan","IBimbingan","ILaporan","IPenilaian","INotifikasi","IAkademik"])+''.join(f'{c}->{i}[arrowhead=none];' for c,i in [("A","IAuth"),("PD","IPendaftaran"),("PN","IPenempatan"),("B","IBimbingan"),("L","ILaporan"),("N","IPenilaian"),("NT","INotifikasi"),("AD","IAkademik")])+''.join(f'{c}->{i}[{dep}];' for c,i in [("UI","IAuth"),("UI","IPendaftaran"),("UI","IPenempatan"),("UI","IBimbingan"),("UI","ILaporan"),("UI","IPenilaian"),("PN","IPendaftaran"),("B","IPenempatan"),("L","IPenempatan"),("N","ILaporan"),("N","IAkademik"),("N","INotifikasi")]))
gv('deploy','node[shape=box3d];subgraph cluster_c{label="«device» Perangkat pengguna";B[label="«executionEnvironment» Browser (PWA)"];}subgraph cluster_p{label="Server kampus atau cloud (ASUMSI, perlu verifikasi)";LB[label="«executionEnvironment» Nginx / load balancer"];A[label="«node» App server x2\\n«artifact» kkn-api"];R[label="«node» Redis"];W[label="«executionEnvironment» Worker\\n«artifact» kkn-worker"];DB[label="«node» PostgreSQL primary\\n+ replica"];BK[label="«node» Penyimpanan backup terpisah"];O[label="«node» Object storage"];}X[label="«node» SIAKAD (opsional)"];B->LB[dir=none,label="HTTPS"];LB->A[dir=none,label="HTTP"];A->R[dir=none,label="RESP/TLS"];R->W[dir=none,label="RESP/TLS"];A->DB[dir=none,label="TCP/TLS"];W->DB[dir=none];DB->BK[dir=none,label="backup"];A->O[dir=none,label="HTTPS"];A->X[dir=none,label="HTTPS / ekspor file"];')
f,ax=canvas(84,66);ax.add_patch(Rectangle((20,1),44,63,fill=False,ec=C));txt(ax,42,62,'Sistem Layanan KKN Tematik',9,weight='bold')
uc={'1':('UC-01 Pendaftaran peserta',42,55),'2':('UC-02 Penempatan desa',42,45),'3':('UC-03 Bimbingan dosen',42,35),'4':('UC-04 Laporan kegiatan',42,25),'5':('UC-05 Penilaian dan rekap',42,15),'6':('Autentikasi',42,6)}
for l,x,y in uc.values():ax.add_patch(Ellipse((x,y),30,5.6,fc='#EEF5F6',ec=C));txt(ax,x,y,l,7.5)
for x,y,n,l in [(8,48,'Mahasiswa','134'),(8,22,'Panitia','125'),(76,44,'Pemerintah Desa','25'),(76,20,'DPL','345')]:
    stick(x,y,n)
    for u in l:line(ax,(x+(3 if x<42 else -3),y+1),(uc[u][1]+(-15 if x<42 else 15),uc[u][2]))
line(ax,(52,52.5),(52,8),'--',True);txt(ax,56,8.5,'«include»',6.5);txt(ax,42,2.8,'Semua UC menyertakan Autentikasi',6.5)
save(f,'usecase')
seq('sequence',[':Admin',':Controller/RBAC',':GradingService',':PostgreSQL',':Antrean',':Worker'],
[(0,1,'finalize(periode)',0),(1,2,'finalize(periode)',0),(2,3,'BEGIN; baca assessments',0),(3,2,'daftar nilai',1),(2,3,'tulis final_grades + audit_logs',0),(2,3,'COMMIT',0),(2,4,'enqueue(notifikasi)',0),(2,1,'ringkasan hasil',1),(1,0,'200 OK',1),(4,5,'ambil job; kirim pesan',0)],(2,6,'alt [nilai lengkap]   (else: ROLLBACK, tampilkan nilai yang kurang)'))
lanes('activity',['Mahasiswa','Sistem','Fakultas/Panitia'],{'s':(0,0,'','s'),'a':(0,1,'Isi formulir online','a'),'k':(0,2,'Serahkan berkas fisik','a'),'b':(2,3,'Periksa berkas','a'),'d':(2,4,'lengkap?','d'),'c':(0,4,'Lengkapi berkas','a'),'h':(1,5,'Catat status verifikasi','a'),'n':(1,6,'Kirim notifikasi','a'),'f':(1,7,'','f')},
[('s','a',''),('a','k',''),('k','b',''),('b','d',''),('d','c','[tidak]'),('c','k',''),('d','h','[ya]'),('h','n',''),('n','f','')])
gv('state','node[style="rounded,filled"];s[shape=circle,fillcolor=black,label="",width=.2];f[shape=doublecircle,fillcolor=black,label="",width=.15];D[label="Draft"];A[label="Diajukan"];V[label="Terverifikasi"];R[label="Perlu Perbaikan"];U[label="Diusulkan Penempatan"];P[label="Ditempatkan"];E[label="Selesai"];s->D;D->A[label="ajukan"];A->V[label="verifikasi [berkas lengkap]"];A->R[label="tolak / catat alasan"];R->A[label="ajukanUlang [periode buka]"];V->U[label="usulkan [kuota > 0]"];U->P[label="setujui [pihak berwenang] / notifikasi"];U->V[label="kembalikan"];P->E[label="nilaiDisahkan"];E->f;')
gv('layer','node[width=4.8];A[label="Presentation: REST Controller, RBAC"];B[label="Application: service per modul"];C[label="Domain: entitas, aturan, interface"];D[label="Infrastructure: Repository, Adapter"];A->B->C;D->C[style=dashed,arrowhead=onormal,label="realisasi"];')
gv('style','rankdir=TB;subgraph cluster_a{label="Satu unit deploy, satu basis data";node[width=1.5];a[label="Pendaftaran"];b[label="Penempatan"];c[label="Bimbingan"];d[label="Laporan"];e[label="Penilaian"];n[label="Notifikasi"];a->b->c[label="interface"];d->e[label="interface"];c->n[style=invis];b->d;}DB[label="PostgreSQL",shape=cylinder];e->DB;n->DB;')
