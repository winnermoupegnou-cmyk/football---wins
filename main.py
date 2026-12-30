import pygame,math,random,os
pygame.init()
W,H=1600,720
s=pygame.display.set_mode((W,H),pygame.FULLSCREEN|pygame.SCALED)
clock=pygame.time.Clock()
img=None
for d in [".","/storage/emulated/0/Download","/storage/emulated/0/Pictures"]:
    try:
        for f in os.listdir(d):
            if f.lower().endswith((".png",".jpg",".jpeg")):
                try:
                    im=pygame.image.load(os.path.join(d,f))
                    if im.get_width()>im.get_height():
                        img=pygame.transform.scale(im,(W,H));break
                except:pass
    except:pass
    if img:break
def txt(t,x,y,sz=36,c=(255,255,255)):
    f=pygame.font.SysFont(None,sz);im=f.render(t,True,c)
    s.blit(im,im.get_rect(center=(x,y)))
def btn(x,y,w,h,t,c):
    pygame.draw.rect(s,c,(x,y,w,h),border_radius=16)
    pygame.draw.rect(s,(255,210,0),(x,y,w,h),3,border_radius=16)
    txt(t,x+w//2,y+h//2,34)
PAYS="FRANCE ARGENTINE BRESIL ANGLETERRE ESPAGNE ALLEMAGNE ITALIE PORTUGAL CONGO SENEGAL MAROC JAPON BELGIQUE PAYS-BAS CROATIE URUGUAY COLOMBIE MEXIQUE USA CANADA CAMEROUN NIGERIA GHANA ALGERIE TUNISIE EGYPTE MALI COREE DANEMARK SUISSE AUTRICHE".split()
PAYS.insert(23,"COTE D IVOIRE")
CLUBS="LIVERPOOL PSG REAL BARCA BAYERN CITY ARSENAL INTER MILAN DORTMUND CHELSEA NAPLES TOTTENHAM NEWCASTLE ATLETICO SEVILLE VALENCE JUVENTUS ROMA LAZIO LEIPZIG LEVERKUSEN MARSEILLE MONACO LYON LILLE PORTO BENFICA AJAX CELTIC GALATASARAY".split()
CLUBS.insert(12,"MAN UNITED")
COUL=[(0,80,200),(220,30,30),(250,220,0),(0,160,90),(240,240,240),(120,0,180),(250,130,0),(30,60,180)]
STARS={"FRANCE":["Maignan","Kounde","Saliba","Upamecano","Theo","Tchouameni","Rabiot","Griezmann","Dembele","Mbappe","Barcola"],"MAROC":["Bounou","Hakimi","Aguerd","Saiss","Mazraoui","Amrabat","Ounahi","Ziyech","Diaz","En-Nesyri","Ezzalzouli"],"ARGENTINE":["Martinez","Molina","Romero","Otamendi","Tagliafico","De Paul","Mac Allister","Fernandez","Messi","Alvarez","Lautaro"],"BRESIL":["Alisson","Danilo","Marquinhos","Gabriel","Arana","Casemiro","Guimaraes","Paqueta","Raphinha","Endrick","Vinicius"],"PORTUGAL":["Costa","Cancelo","Dias","Pepe","Mendes","Vitinha","Palhinha","Fernandes","Silva","Ronaldo","Leao"],"CONGO":["Mpasi","Kalulu","Mbemba","Tuanzebe","Masuaku","Moutoussamy","Kayembe","Pickel","Wissa","Bakambu","Elia"],"SENEGAL":["Mendy","Sabaly","Koulibaly","Diallo","Jakobs","Gueye","Pape Sarr","Ndiaye","Ismaila Sarr","Jackson","Mane"],"PSG":["Donnarumma","Hakimi","Marquinhos","Pacho","Mendes","Vitinha","Ruiz","Neves","Dembele","Ramos","Kvaratskhelia"],"REAL":["Courtois","Carvajal","Militao","Rudiger","Mendy","Valverde","Tchouameni","Bellingham","Rodrygo","Mbappe","Vinicius"],"BARCA":["Ter Stegen","Kounde","Cubarsi","Araujo","Balde","De Jong","Pedri","Olmo","Yamal","Lewandowski","Raphinha"],"LIVERPOOL":["Alisson","Alexander","Konate","Van Dijk","Robertson","Gravenberch","Mac Allister","Szoboszlai","Salah","Nunez","Diaz"],"CITY":["Ederson","Walker","Dias","Gvardiol","Akanji","Rodri","Bernardo","De Bruyne","Foden","Haaland","Doku"]}
SURNOMS="Diallo Traore Silva Santos Kane Muller Rossi Garcia Lopez Kim Tanaka Novak Haddad Benali Okafor Mensah Kone Diop Sow Barry Costa Pereira Dubois Moreau Fischer Weber Conti Park Ali Hassan Ndiaye Fall Gueye Sarr".split()
MARCHE=[["Mbappe",180,30],["Haaland",170,28],["Yamal",160,25],["Vinicius",150,24],["Bellingham",140,22],["Salah",90,20],["Kane",95,21],["Musiala",120,19],["Wirtz",115,18],["Saka",105,17],["Osimhen",85,16],["Leao",80,15]]
def nom(eq,pos):
    n=liste[eq]
    return STARS[n][pos] if n in STARS else SURNOMS[(eq*11+pos)%len(SURNOMS)]
PEAUX=[(255,220,180),(240,200,160),(200,150,110),(160,110,75),(120,80,55)]
CHEVEUX=[(25,18,12),(90,60,30),(200,170,90),(180,180,180),(220,60,40)]
TENUES=[(20,20,60),(120,0,30),(0,90,50),(240,240,240),(90,0,140)]
state="menu";mode=0;level=1;page=0;type_sel="PAYS"
LEVELS=["FACILE","NORMAL","DIFFICILE","LEGENDE"];AISPD=[.72,1,1.18,1.35]
teamA=0;teamB=1;liste=PAYS;vol=70;mus=70;vib=1
coach="";peau_c=2;cheveux_c=0;tenue_c=0
club=0;budget=250;journee=1;points=0;saison=2026
fixtures=[];offre_club=-1;cible=0;salaire=20;reponse=""
msg="";msgT=0;score=[0,0];temps=0;mi=1
ball=[800,360,0,0,-1,0];players=[];joy=[0,0,0,0,0]
FORM=[(90,360),(280,110),(280,270),(280,450),(280,610),(520,180),(480,360),(520,540),(720,130),(760,360),(720,590)]
def nouvelle_saison():
    global fixtures,journee,points
    fixtures=[i for i in range(32) if i!=club]
    random.shuffle(fixtures);fixtures=fixtures[:10]
    journee=1;points=0
def prochain():
    return fixtures[journee-1] if journee<=10 else fixtures[0]
def kickoff(team):
    for p in players:
        x,y=FORM[p[3]]
        p[0],p[1]=(1600-x if p[2] else x),y
    ball[0],ball[1],ball[2],ball[3]=800,360,0,0
    ball[4]=9 if team==0 else 20
def start():
    global players,score,temps,mi,state
    players=[[x,y,0,i,x,y] for i,(x,y) in enumerate(FORM)]
    players+=[[1600-x,y,1,i,1600-x,y] for i,(x,y) in enumerate(FORM)]
    score=[0,0];temps=0;mi=1;kickoff(0);state="match"
def draw_coach(x,y,ech=1):
    peau=PEAUX[peau_c]
    pygame.draw.line(s,(30,30,40),(x-18*ech,y+70*ech),(x-22*ech,y+150*ech),int(22*ech))
    pygame.draw.line(s,(30,30,40),(x+18*ech,y+70*ech),(x+22*ech,y+150*ech),int(22*ech))
    pygame.draw.line(s,peau,(x-42*ech,y-10*ech),(x-75*ech,y+60*ech),int(20*ech))
    pygame.draw.line(s,peau,(x+42*ech,y-10*ech),(x+75*ech,y+60*ech),int(20*ech))
    pygame.draw.rect(s,TENUES[tenue_c],(x-48*ech,y-35*ech,96*ech,115*ech),border_radius=int(18*ech))
    pygame.draw.rect(s,(255,210,0),(x-48*ech,y-35*ech,96*ech,115*ech),3,border_radius=int(18*ech))
    pygame.draw.circle(s,peau,(x,y-75*ech),int(38*ech))
    pygame.draw.arc(s,CHEVEUX[cheveux_c],(x-38*ech,y-118*ech,76*ech,60*ech),0,3.2,int(26*ech))
    pygame.draw.circle(s,(0,0,0),(x-14*ech,y-78*ech),int(4*ech))
    pygame.draw.circle(s,(0,0,0),(x+14*ech,y-78*ech),int(4*ech))
def draw_p(p,t):
    i=players.index(p);eq=teamA if p[2]==0 else teamB
    col=COUL[eq%8];x,y=int(p[0]),int(p[1]);peau=PEAUX[i%5]
    c=math.sin(t*14+i)*7
    pygame.draw.ellipse(s,(0,90,35),(x-20,y+24,40,12))
    pygame.draw.line(s,peau,(x-6,y+12),(x-10+c,y+32),7)
    pygame.draw.line(s,peau,(x+6,y+12),(x+10-c,y+32),7)
    pygame.draw.circle(s,(20,20,20),(x-10+int(c),y+34),6)
    pygame.draw.circle(s,(20,20,20),(x+10-int(c),y+34),6)
    pygame.draw.rect(s,(245,245,245) if p[2]==0 else (30,30,30),(x-14,y+2,28,16),border_radius=4)
    pygame.draw.line(s,peau,(x-14,y-14),(x-26,y+4-c),7)
    pygame.draw.line(s,peau,(x+14,y-14),(x+26,y+4+c),7)
    pygame.draw.rect(s,col,(x-16,y-22,32,28),border_radius=8)
    pygame.draw.rect(s,(255,255,255),(x-16,y-22,32,28),2,border_radius=8)
    txt(str(p[3]+1),x,y-8,24,(0,0,0) if col in [(240,240,240),(250,220,0)] else (255,255,255))
    pygame.draw.circle(s,peau,(x,y-34),12)
    pygame.draw.arc(s,(25,18,12),(x-12,y-48,24,20),0,3.2,9)
    pygame.draw.rect(s,(0,0,0),(x-52,y+40,104,26),border_radius=8)
    txt(nom(eq,p[3]),x,y+53,24,(255,255,120))
    if ball[4]==i:pygame.draw.circle(s,(255,255,0),(x,y),34,3)
def nearest(team):
    b=None;bd=99999
    for i,p in enumerate(players):
        if p[2]==team and p[3]:
            d=math.hypot(p[0]-ball[0],p[1]-ball[1])
            if d<bd:bd,b=d,i
    return b
def shoot(team):
    ball[4]=-1;ball[5]=team
    gx=1580 if team==0 else 20;gy=360+random.randint(-70,70)
    dx,dy=gx-ball[0],gy-ball[1];d=math.hypot(dx,dy) or 1
    ball[2],ball[3]=dx/d*900,dy/d*900
def passe(team):
    global msg,msgT
    mates=[i for i,p in enumerate(players) if p[2]==team and i!=ball[4] and p[3]]
    if not mates:return
    i=random.choice(mates)
    defs=sorted([p[0] for p in players if p[2]!=team],reverse=(team==1))
    lim=defs[1]
    if (team==0 and players[i][0]>lim>ball[0]) or (team==1 and players[i][0]<lim<ball[0]):
        msg,msgT="HORS-JEU !",2;ball[4]=11 if team==0 else 0;return
    ball[4]=-2;ball[5]=team
    dx,dy=players[i][0]-ball[0],players[i][1]-ball[1]
    d=math.hypot(dx,dy) or 1;ball[2],ball[3]=dx/d*650,dy/d*650
def sortie():
    global msg,msgT
    if ball[1]<45 or ball[1]>675:
        msg,msgT="TOUCHE",2;ball[1]=max(55,min(665,ball[1]))
        ball[2]=ball[3]=0;ball[4]=nearest(1-ball[5])
        players[ball[4]][0],players[ball[4]][1]=ball[0],ball[1]
    elif ball[0]<45 or ball[0]>1555:
        cote=0 if ball[0]<45 else 1
        if ball[5]==cote:
            msg,msgT="CORNER",2
            ball[0]=60 if cote==0 else 1540
            ball[1]=60 if ball[1]<360 else 660
            ball[4]=nearest(1-cote)
        else:
            msg,msgT="SORTIE DE BUT",2;ball[4]=0 if cote==0 else 11
        ball[2]=ball[3]=0
def clic_sel(x,y):
    global page
    if 1180<x<1450 and 620<y<700:page=min(page+1,(len(liste)-1)//12);return -1
    if 700<x<970 and 620<y<700:page=max(page-1,0);return -1
    for k in range(12):
        i=page*12+k
        if i>=len(liste):break
        bx,by=120+(k%4)*370,140+(k//4)*155
        if bx<x<bx+330 and by<y<by+125:return i
    return -2
run=True
while run:
    dt=min(clock.tick(60)/1000,.033);t=pygame.time.get_ticks()/1000
    for e in pygame.event.get():
        if e.type==pygame.QUIT:run=False
        if e.type==pygame.MOUSEBUTTONUP:joy[0]=0
        if e.type==pygame.MOUSEMOTION and joy[0] and state=="match":
            dx,dy=e.pos[0]-joy[1],e.pos[1]-joy[2];d=math.hypot(dx,dy)
            joy[3],joy[4]=(dx/d,dy/d) if d>10 else (0,0)
        if e.type==pygame.TEXTINPUT and state=="coach" and len(coach)<14:coach+=e.text
        if e.type==pygame.KEYDOWN and state=="coach" and e.key==pygame.K_BACKSPACE:coach=coach[:-1]
        if e.type!=pygame.MOUSEBUTTONDOWN:continue
        x,y=e.pos
        if state=="menu":
            if 980<x<1500 and 440<y<540:level=(level+1)%4
            elif 980<x<1500 and 555<y<655:mode=3;state="coach"
            elif 250<x<1020 and 195<y<330:mode=0;type_sel="PAYS";liste=PAYS;page=0;state="sel"
            elif 250<x<1020 and 330<y<500:mode=1;type_sel="PAYS";liste=PAYS;page=0;state="sel"
            elif 250<x<1020 and 510<y<645:mode=2;type_sel="CLUBS";liste=CLUBS;page=0;state="sel"
            elif 1450<x<1570 and 30<y<120:state="param"
        elif state in ("sel","sel2"):
            if 1180<x<1520 and 20<y<95 and state=="sel":
                type_sel="CLUBS" if type_sel=="PAYS" else "PAYS"
                liste=CLUBS if type_sel=="CLUBS" else PAYS;page=0
            else:
                i=clic_sel(x,y)
                if state=="sel" and i>=0:teamA=i;page=0;state="sel2"
                elif state=="sel2" and i>=0 and i!=teamA:teamB=i;start()
                if x<220 and y>620:
                    if state=="sel2":page=0;state="sel"
                    else:state="menu"
        elif state=="param":
            if 500<x<1100 and 215<y<265:vol=max(0,min(100,int((x-500)/6)))
            if 500<x<1100 and 335<y<385:mus=max(0,min(100,int((x-500)/6)))
            if 650<x<950 and 440<y<530:vib=1-vib
            if 650<x<950 and 570<y<660:state="menu"
        elif state=="coach":
            if 700<x<790 and 250<y<330:peau_c=(peau_c-1)%5
            if 1120<x<1210 and 250<y<330:peau_c=(peau_c+1)%5
            if 700<x<790 and 350<y<430:cheveux_c=(cheveux_c-1)%5
            if 1120<x<1210 and 350<y<430:cheveux_c=(cheveux_c+1)%5
            if 700<x<790 and 450<y<530:tenue_c=(tenue_c-1)%5
            if 1120<x<1210 and 450<y<530:tenue_c=(tenue_c+1)%5
            if 850<x<1350 and 590<y<680 and coach:liste=CLUBS;page=0;state="clubsel"
            if x<220 and y>620:state="menu"
        elif state=="clubsel":
            i=clic_sel(x,y)
            if i>=0:
                club=teamA=i;liste=CLUBS;nouvelle_saison()
                teamB=prochain();state="bureau"
        elif state=="bureau":
            if 550<x<1250 and 250<y<335:liste=CLUBS;teamA=club;teamB=prochain();start()
            elif 550<x<1250 and 350<y<435:state="market"
            elif 550<x<1250 and 450<y<535:state="training"
            elif 550<x<1250 and 550<y<635:state="standings"
            elif x<220 and y>620:state="menu"
        elif state=="market":
            for k in range(12):
                bx,by=80+(k%4)*390,150+(k//4)*120
                if bx<x<bx+360 and by<y<by+100:
                    cible=k;salaire=MARCHE[k][2];reponse=""
            if 500<x<620 and 545<y<625:salaire=max(1,salaire-2)
            if 980<x<1100 and 545<y<625:salaire+=2
            if 650<x<950 and 545<y<625:
                nom_j,prix,demande=MARCHE[cible]
                if budget<prix:reponse="Pas assez de budget !"
                elif random.random()<min(.95,max(.1,salaire/demande*.75)):
                    budget-=prix;reponse=nom_j+" accepte ! Il signe chez toi !"
                else:reponse=nom_j+" refuse ton offre. Il est libre de son choix."
            if x<260 and y>620:state="bureau"
        elif state in ("training","standings"):
            if state=="training" and 550<x<1050 and 400<y<500:msg,msgT="Entrainement termine !",2
            if x<260 and y>600:state="bureau"
        elif state=="offre_coach":
            if 350<x<750 and 470<y<570:
                club=teamA=offre_club;nouvelle_saison();teamB=prochain()
                msg,msgT="Tu es le nouvel entraineur de "+CLUBS[club]+" !",3
                state="bureau"
            if 850<x<1250 and 470<y<570:
                msg,msgT="Tu refuses, tu restes a "+CLUBS[club],3;state="bureau"
        elif state=="match":
            if x>1480 and y<90:state="pause"
            elif x<360 and y>380:joy=[1,x,y,0,0]
            elif 1180<x<1330 and 500<y<650:
                if ball[4]>=0 and players[ball[4]][2]==0:shoot(0)
            elif 1350<x<1500 and 380<y<530:
                if ball[4]>=0 and players[ball[4]][2]==0:passe(0)
            elif 1350<x<1500 and 540<y<690:
                i=nearest(0);d=math.hypot(players[i][0]-ball[0],players[i][1]-ball[1])
                if d<70:ball[4]=i;ball[5]=0
                elif d<130 and ball[4]>=0 and players[ball[4]][2]==1:msg,msgT="FAUTE ! Coup franc",2
        elif state=="pause":
            if 550<x<1050 and 250<y<350:state="match"
            elif 550<x<1050 and 380<y<480:state="bureau" if mode==3 else "menu"
        elif state=="fin" and 550<x<1050 and 500<y<600:
            if mode==3:
                points+=3 if score[0]>score[1] else 1 if score[0]==score[1] else 0
                journee+=1
                if journee==12:
                    saison+=1;budget+=80
                    msg,msgT="Nouvelle saison "+str(saison)+"-"+str(saison+1)+" !",3
                    nouvelle_saison()
                teamB=prochain()
                if random.random()<.35:
                    offre_club=random.choice([i for i in range(32) if i!=club])
                    state="offre_coach"
                else:state="bureau"
            else:state="menu"
    if state=="match":
        temps+=dt
        if temps>90:
            if mi==1:mi=2;temps=0;kickoff(1);msg,msgT="MI-TEMPS",2
            else:state="fin"
        me=nearest(0)
        for i,p in enumerate(players):
            if p[3]==0:
                tx=90 if p[2]==0 else 1510;ty=max(270,min(450,ball[1]))
                sp=260*AISPD[level] if p[2] else 260
            elif i==me:
                tx,ty=p[0]+joy[3]*100,p[1]+joy[4]*100
                sp=330 if joy[3] or joy[4] else 0
            elif ball[4]==i and p[2]==1:
                tx,ty,sp=60,360,250*AISPD[level]
                if p[0]<420 and random.random()<dt*.8:shoot(1)
                elif random.random()<dt*.5:passe(1)
            elif i==nearest(1) and not (ball[4]>=0 and players[ball[4]][2]==1):
                tx,ty,sp=ball[0],ball[1],265*AISPD[level]
            else:
                tx,ty,sp=p[4]+(ball[0]-800)*.25,p[5],210
            dx,dy=tx-p[0],ty-p[1];d=math.hypot(dx,dy)
            if d>8 and sp:p[0]+=dx/d*sp*dt;p[1]+=dy/d*sp*dt
            p[0]=max(50,min(1550,p[0]));p[1]=max(55,min(665,p[1]))
        if ball[4]>=0:
            o=players[ball[4]]
            ball[0]=o[0]+(26 if o[2]==0 else -26);ball[1]=o[1]+14;ball[5]=o[2]
            if o[2]==1 and math.hypot(players[me][0]-o[0],players[me][1]-o[1])<42 and random.random()<dt*2:ball[4]=me
        else:
            ball[0]+=ball[2]*dt;ball[1]+=ball[3]*dt;ball[2]*=.985;ball[3]*=.985
            if ball[0]>1555 and 290<ball[1]<430:score[0]+=1;msg,msgT="BUT !",2;kickoff(1)
            elif ball[0]<45 and 290<ball[1]<430:score[1]+=1;msg,msgT="But encaisse",2;kickoff(0)
            elif ball[1]<45 or ball[1]>675 or ball[0]<45 or ball[0]>1555:sortie()
            else:
                for i,p in enumerate(players):
                    if math.hypot(p[0]-ball[0],p[1]-ball[1])<32 and abs(ball[2])<720:
                        ball[4]=i;ball[5]=p[2];break
    if msgT>0:msgT-=dt
    s.fill((10,20,80))
    if state=="menu":
        if img:s.blit(img,(0,0))
        else:
            txt("FOOTBALL WINS",800,90,80,(255,210,0))
            btn(250,195,770,135,"MATCH AMICAL",(0,150,60))
            btn(250,330,770,170,"2 JOUEURS",(0,90,200))
            btn(250,510,770,135,"LIGUE DES CHAMPIONS",(120,0,180))
        btn(980,440,520,100,"NIVEAU : "+LEVELS[level],(30,140,160))
        btn(980,555,520,100,"CARRIERE",(170,40,200))
    elif state in ("sel","sel2","clubsel"):
        titre="CHOISIS TON CLUB" if state=="clubsel" else "CHOISIS TON EQUIPE" if state=="sel" else "CHOISIS L ADVERSAIRE"
        txt(titre+" ("+str(len(liste))+")",620,65,54,(255,210,0))
        if state=="sel":btn(1180,20,340,75,"VOIR : "+("CLUBS" if type_sel=="PAYS" else "PAYS"),(200,120,0))
        for k in range(12):
            i=page*12+k
            if i>=len(liste):break
            btn(120+(k%4)*370,140+(k//4)*155,330,125,liste[i],COUL[i%8])
        btn(30,620,190,80,"RETOUR",(90,90,90))
        btn(700,620,270,80,"PRECEDENT",(90,90,90))
        btn(1180,620,270,80,"SUIVANT",(0,150,60))
        txt("Page "+str(page+1)+"/3",1075,660,36)
    elif state=="param":
        txt("PARAMETRES",800,90,64,(255,210,0))
        txt("Volume : "+str(vol),800,190,40)
        pygame.draw.rect(s,(80,80,80),(500,225,600,30));pygame.draw.rect(s,(0,200,100),(500,225,vol*6,30))
        txt("Musique : "+str(mus),800,310,40)
        pygame.draw.rect(s,(80,80,80),(500,345,600,30));pygame.draw.rect(s,(0,200,100),(500,345,mus*6,30))
        btn(650,440,300,90,"Vibration : "+("OUI" if vib else "NON"),(0,120,160))
        btn(650,570,300,90,"RETOUR",(90,90,90))
    elif state=="coach":
        txt("CREE TON ENTRAINEUR",800,60,58,(255,210,0))
        draw_coach(350,330,1.15)
        txt(coach if coach else "Ton nom",350,580,44,(255,255,120))
        pygame.draw.rect(s,(255,255,255),(700,140,510,80),border_radius=14)
        txt(coach if coach else "Touche le clavier, ecris ton nom",955,180,36,(0,0,0))
        for yy,label in [(290,"Peau"),(390,"Cheveux"),(490,"Tenue")]:
            btn(700,yy-40,90,80,"<",(90,90,90))
            txt(label,955,yy,42)
            btn(1120,yy-40,90,80,">",(90,90,90))
        btn(850,590,500,90,"CHOISIR MON EQUIPE",(0,150,60))
        btn(30,630,190,70,"RETOUR",(90,90,90))
    elif state=="bureau":
        draw_coach(180,300,.8)
        txt(coach,180,470,36,(255,255,120))
        txt("BUREAU DE "+coach.upper(),900,70,54,(255,210,0))
        txt("Saison "+str(saison)+"-"+str(saison+1)+"   "+CLUBS[club],900,125,40)
        txt("Budget : "+str(budget)+" M   Points : "+str(points),900,170,36)
        etape="FINALE" if journee==11 else "Journee "+str(journee)+"/10"
        txt(etape+" : prochain match contre "+CLUBS[prochain()],900,215,36,(255,255,120))
        btn(550,250,700,85,"JOUER LE MATCH",(0,150,60))
        btn(550,350,700,85,"MARCHE DES TRANSFERTS",(0,90,200))
        btn(550,450,700,85,"ENTRAINEMENT",(200,120,0))
        btn(550,550,700,85,"CLASSEMENT",(120,0,180))
        btn(30,630,190,70,"MENU",(90,90,90))
    elif state=="market":
        txt("MARCHE - Choisis le joueur que tu veux",800,60,50,(255,210,0))
        txt("Budget : "+str(budget)+" M",800,110,38)
        for k,(nj,prix,dem) in enumerate(MARCHE):
            bx,by=80+(k%4)*390,150+(k//4)*120
            btn(bx,by,360,100,nj+"  "+str(prix)+"M",(0,150,60) if k==cible else (60,60,90))
        txt("Salaire propose a "+MARCHE[cible][0]+" : "+str(salaire)+" M/an",800,525,40)
        btn(500,545,120,80,"-",(200,40,40))
        btn(650,545,300,80,"PROPOSER",(0,150,60))
        btn(980,545,120,80,"+",(0,150,60))
        if reponse:txt(reponse,800,665,38,(255,255,120))
        btn(30,620,190,80,"RETOUR",(90,90,90))
    elif state in ("training","standings"):
        if state=="training":
            txt("ENTRAINEMENT",800,100,56,(255,210,0))
            txt("Travaille les passes et les tirs avec ton equipe",800,300,40)
            btn(550,400,500,100,"S ENTRAINER",(200,120,0))
        else:
            txt("CLASSEMENT - Saison "+str(saison)+"-"+str(saison+1),800,90,52,(255,210,0))
            txt("1. "+CLUBS[club]+" : "+str(points)+" pts",800,230,46)
            txt("Prochain : "+CLUBS[prochain()],800,330,40)
            for k in range(5):
                if journee+k<=10:txt("J"+str(journee+k)+" : "+CLUBS[fixtures[journee+k-1]],800,400+k*45,36)
        btn(30,610,230,80,"RETOUR",(90,90,90))
    elif state=="offre_coach":
        txt("OFFRE POUR TOI, "+coach.upper()+" !",800,140,56,(255,210,0))
        draw_coach(800,360,.9)
        txt(CLUBS[offre_club]+" veut te recruter comme entraineur",800,380,44)
        txt("Tu quittes "+CLUBS[club]+" ?",800,435,40)
        btn(350,470,400,100,"ACCEPTER",(0,150,60))
        btn(850,470,400,100,"REFUSER",(200,40,40))
    elif state in ("match","pause","fin"):
        for i in range(10):
            pygame.draw.rect(s,(34,150,64) if i%2==0 else (28,132,56),(i*160,0,160,H))
        pygame.draw.rect(s,(255,255,255),(45,45,1510,630),4)
        pygame.draw.line(s,(255,255,255),(800,45),(800,675),4)
        pygame.draw.circle(s,(255,255,255),(800,360),92,4)
        pygame.draw.circle(s,(255,255,255),(800,360),6)
        pygame.draw.rect(s,(255,255,255),(45,170,240,380),4)
        pygame.draw.rect(s,(255,255,255),(1315,170,240,380),4)
        pygame.draw.rect(s,(255,255,255),(45,260,95,200),4)
        pygame.draw.rect(s,(255,255,255),(1460,260,95,200),4)
        pygame.draw.circle(s,(255,255,255),(205,360),6)
        pygame.draw.circle(s,(255,255,255),(1395,360),6)
        pygame.draw.arc(s,(255,255,255),(205,270,180,180),-1.1,1.1,4)
        pygame.draw.arc(s,(255,255,255),(1215,270,180,180),2.0,4.3,4)
        for cx,cy in [(45,45),(1555,45),(45,675),(1555,675)]:
            pygame.draw.circle(s,(255,255,255),(cx,cy),22,3)
        pygame.draw.rect(s,(245,245,245),(8,290,37,140))
        pygame.draw.rect(s,(245,245,245),(1555,290,37,140))
        pygame.draw.rect(s,(0,0,0),(8,290,37,140),3)
        pygame.draw.rect(s,(0,0,0),(1555,290,37,140),3)
        for p in sorted(players,key=lambda q:q[1]):draw_p(p,t)
        pygame.draw.circle(s,(255,255,255),(int(ball[0]),int(ball[1])),13)
        pygame.draw.circle(s,(0,0,0),(int(ball[0]),int(ball[1])),13,2)
        pygame.draw.circle(s,(0,0,0),(int(ball[0]),int(ball[1])),5)
        pygame.draw.rect(s,(0,0,0),(430,0,740,86),border_radius=14)
        txt(liste[teamA]+" "+str(score[0])+" - "+str(score[1])+" "+liste[teamB],800,30,42,(255,210,0))
        txt(str(mi)+"e mi-temps  "+str(int(temps))+"   Niveau "+LEVELS[level],800,66,30)
        pygame.draw.circle(s,(255,255,255),(190,560),95,4)
        pygame.draw.circle(s,(255,255,255),(190+int(joy[3]*45),560+int(joy[4]*45)),42)
        btn(1180,500,150,150,"TIR",(220,40,40))
        btn(1350,380,150,150,"PASSE",(0,120,220))
        btn(1350,540,150,150,"TACLE",(240,150,0))
        txt("II",1525,45,48)
        if state=="pause":
            s.fill((0,0,0));txt("PAUSE",800,150,70,(255,210,0))
            btn(550,250,500,100,"REPRENDRE",(0,150,60))
            btn(550,380,500,100,"QUITTER",(200,40,40))
        if state=="fin":
            txt("FIN DU MATCH",800,250,76,(255,210,0))
            txt(liste[teamA]+" "+str(score[0])+" - "+str(score[1])+" "+liste[teamB],800,360,54)
            btn(550,500,500,100,"CONTINUER",(0,150,60))
    if msgT>0 and msg:txt(msg,800,180,64,(255,255,0))
    pygame.display.flip()
pygame.quit()