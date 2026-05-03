import csv
from PyQt5.QtWidgets import *
from PyQt5 import uic
import sys

def charger():
    try:
        f=open("employes.csv",'r')
        x=csv.reader(f,delimiter=";")
        l=["id","nom","prenom","poste","salaire","departement"]
        y=next(x)
        ok=True
        for j in range(0,6):
            if y[j]!=l[j]:
                ok=False
        if not ok:
            return
        mi=None
        ma=None
        s=0
        n=0
        for i in x:
            if len(i)==6:
                try:
                    sal=float(i[4])
                    n+=1
                    if mi is None or sal<mi:
                        mi=sal
                    if ma is None or sal>ma:
                        ma=sal
                    s+=sal
                except ValueError:
                    pass
        f.close()
        if n>0:
            m.tot.setText(str(n))
            m.min.setText(str(mi))
            m.max.setText(str(ma))
            m.moy.setText("%.2f"%(s/n))
    except FileNotFoundError:
        m.tot.setText("fichier introuvable")

def creer():
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        y=0
        for i in x:
            if len(i)>0:
                try:
                    if int(i[0])>y:
                        y=int(i[0])
                except ValueError:
                    continue
        f.close()
        nom=m.nom.text()
        pre=m.pre.text()
        ps=m.ps.text()
        sal=m.sal.text()
        dep=m.dep.text()
        if not valid(y+1,nom,pre,ps,sal,dep):
            m.mes.setText("données invalides")
            return
        f=open("employes.csv","a")
        w=csv.writer(f,delimiter=";")
        w.writerow([y+1,nom,pre,ps,sal,dep])
        f.close()
        m.mes.setText("employé ajouté avec succès")
        m.nom.clear()
        m.pre.clear()
        m.ps.clear()
        m.sal.clear()
        m.dep.clear()
    except FileNotFoundError:
        m.mes.setText("fichier introuvable")

def lire():
    idd=m.eid.text()
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        ok=False
        for i in x:
            if len(i)==0:
                continue
            if i[0]==idd:
                m.nom2.setText(i[1])
                m.pre2.setText(i[2])
                m.ps2.setText(i[3])
                m.sal2.setText(i[4])
                m.dep2.setText(i[5])
                ok=True
                break
        if ok==False:
            m.mes2.setText("employé introuvable")
        f.close()
    except Exception as e:
        print("erreur:",e)

def maj():
    idd=m.eid.text()
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        h=next(x)
        y=list(x)
        f.close()
        f=open("employes.csv","w")
        w=csv.writer(f,delimiter=";")
        w.writerow(h)
        ok=False
        for i in y:
            if len(i)==0:
                continue
            if i[0]!=idd:
                w.writerow(i)
            else:
                w.writerow([idd,m.nom2.text(),m.pre2.text(),m.ps2.text(),m.sal2.text(),m.dep2.text()])
                ok=True
        f.close()
        if ok:
            m.mes2.setText("employé modifié")
        else:
            m.mes2.setText("employé introuvable")
    except Exception as e:
        m.mes2.setText("erreur")
        print(e)

def supp():
    idd=m.eid.text()
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        y=list(x)
        f.close()
        ok=False
        for i in y:
            if len(i)>0 and i[0]==idd:
                ok=True
                break
        if ok==False:
            m.mes2.setText("employé introuvable")
            return
        rep=QMessageBox.question(m,"Confirmation","Confirmer la suppression?",QMessageBox.Yes|QMessageBox.No)
        if rep==QMessageBox.No:
            m.mes2.setText("suppression annulée")
            return
        f=open("employes.csv","w")
        w=csv.writer(f,delimiter=";")
        for i in y:
            if len(i)>0 and i[0]!=idd:
                w.writerow(i)
        f.close()
        m.mes2.setText("employé supprimé")
    except FileNotFoundError:
        m.mes2.setText("fichier introuvable")
def filtred_gui():
    dep=m.edep.text()
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        y=list(x)
        f.close()
        res=""
        ok=False
        for i in y:
            if len(i)==0:
                continue
            if i[5].lower()==dep.lower():
                res+=i[1]+" "+i[2]+" "+i[3]+" "+i[4]+"\n"
                ok=True
        if ok==False:
            m.mes3.setText("departement introuvable")
        else:
            m.res.setText(res)
            m.mes3.setText("")
    except FileNotFoundError:
        m.mes3.setText("fichier introuvable")
def filtres_gui():
    try:
        mn=float(m.emin.text())
        mx=float(m.emax.text())
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        y=list(x)
        f.close()
        res=""
        ok=False
        for i in y:
            if len(i)==0:
                continue
            try:
                if float(i[4])>=mn and float(i[4])<=mx:
                    res+=i[1]+" "+i[2]+" "+i[3]+" "+i[4]+"\n"
                    ok=True
            except:
                continue
        if ok==False:
            m.mes3.setText("aucun résultat")
        else:
            m.res.setText(res)
            m.mes3.setText("")
    except ValueError:
        m.mes3.setText("salaire invalide")
    except FileNotFoundError:
        m.mes3.setText("fichier introuvable")

def trisal_gui():
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        y=list(x)
        f.close()
        o=QInputDialog.getText(m,"Tri","croissant ou decroissant? (c/d):")[0]
        n=len(y)
        ok=True
        while ok:
            ok=False
            for j in range(0,n-1):
                if len(y[j])==0 or len(y[j+1])==0:
                    continue
                if o=="c":
                    if float(y[j][4])>float(y[j+1][4]):
                        y[j],y[j+1]=y[j+1],y[j]
                        ok=True
                else:
                    if float(y[j][4])<float(y[j+1][4]):
                        y[j],y[j+1]=y[j+1],y[j]
                        ok=True
            n=n-1
        f=open("employes.csv","w")
        w=csv.writer(f,delimiter=";")
        w.writerow(["id","nom","prenom","poste","salaire","departement"])
        for i in y:
            w.writerow(i)
        f.close()
        m.mes3.setText("fichier trié")
    except FileNotFoundError:
        m.mes3.setText("fichier introuvable")

def tridep_gui():
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        y=list(x)
        f.close()
        o=QInputDialog.getText(m,"Tri","croissant ou decroissant? (c/d):")[0]
        n=len(y)
        ok=True
        while ok:
            ok=False
            for j in range(0,n-1):
                if len(y[j])==0 or len(y[j+1])==0:
                    continue
                if o=="c":
                    if y[j][5]>y[j+1][5]:
                        y[j],y[j+1]=y[j+1],y[j]
                        ok=True
                else:
                    if y[j][5]<y[j+1][5]:
                        y[j],y[j+1]=y[j+1],y[j]
                        ok=True
            n=n-1
        f=open("employes.csv","w")
        w=csv.writer(f,delimiter=";")
        w.writerow(["id","nom","prenom","poste","salaire","departement"])
        for i in y:
            w.writerow(i)
        f.close()
        m.mes3.setText("fichier trié")
    except FileNotFoundError:
        m.mes3.setText("fichier introuvable")
def expo():
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        h=next(x)
        y=list(x)
        f.close()
        f=open("high_salary.csv","w")
        w=csv.writer(f,delimiter=";")
        w.writerow(h)
        for i in y:
            if len(i)==0:
                continue
            if float(i[4])>4000:
                w.writerow(i)
        f.close()
    except:
        print("Fichier introuvable")

def rap_gui():
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        y=list(x)
        f.close()
        d={}
        for i in y:
            if len(i)==0:
                continue
            dep=i[5].lower()
            if dep not in d:
                d[dep]={'nbre':0,'salaire':0}
            d[dep]['nbre']+=1
            d[dep]['salaire']+=float(i[4])
        f=open("report.txt","w")
        res=""
        for dep in d:
            moy=d[dep]['salaire']/d[dep]['nbre']
            ligne=dep+" : "+"#"*d[dep]['nbre']
            res+=ligne+"\n"
            res+="nombre: "+str(d[dep]['nbre'])+" | moyenne: "+"%.2f"%moy+"\n\n"
            f.write(ligne+"\n")
            f.write("nombre: "+str(d[dep]['nbre'])+" | moyenne: "+"%.2f"%moy+"\n\n")
        f.close()
        m.res2.setText(res)
        m.mes4.setText("rapport généré")
    except:
        m.mes4.setText("erreur")

def expo_gui():
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        h=next(x)
        y=list(x)
        f.close()
        f=open("high_salary.csv","w")
        w=csv.writer(f,delimiter=";")
        w.writerow(h)
        for i in y:
            if len(i)==0:
                continue
            if float(i[4])>4000:
                w.writerow(i)
        f.close()
        m.mes4.setText("exportation terminée")
    except:
        m.mes4.setText("erreur")

def doublons_gui():
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        h=next(x)
        y=list(x)
        f.close()
        vus=[]
        uni=[]
        res=""
        for i in y:
            if len(i)==0:
                continue
            cle=i[1].lower()+i[2].lower()
            if cle not in vus:
                vus.append(cle)
                uni.append(i)
            else:
                res+="doublon détecté: "+i[1]+" "+i[2]+"\n"
        f=open("employes.csv","w")
        w=csv.writer(f,delimiter=";")
        w.writerow(h)
        for i in uni:
            w.writerow(i)
        f.close()
        if res=="":
            m.mes4.setText("aucun doublon trouvé")
        else:
            m.res2.setText(res)
            m.mes4.setText("doublons supprimés")
    except FileNotFoundError:
        m.mes4.setText("fichier introuvable")

def cre():
    f=open("users.csv","w",newline='')
    w=csv.writer(f,delimiter=";")
    w.writerow(["username","password"])
    w.writerow(["admin","1234"])
    f.close()

a=0

def auth():
    global a
    u=w.l1.text()
    p=w.l2.text()
    try:
        f=open("users.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        users=list(x)
        f.close()
        ok=False
        for i in users:
            if i[0]==u and i[1]==p:
                ok=True
                break
        if ok:
            log=open("audit.log","a")
            log.write(u+" connecté avec succès\n")
            log.close()
            w.hide()
            ouvrir()
        else:
            a+=1
            if a>=3:
                w.er.setText("compte verrouillé")
                w.b1.setEnabled(False)
                log=open("audit.log","a")
                log.write(u+" compte verrouillé\n")
                log.close()
            else:
                w.er.setText("identifiants incorrects, essai "+str(a)+"/3")
                log=open("audit.log","a")
                log.write(u+" tentative échouée\n")
                log.close()
    except FileNotFoundError:
        w.er.setText("fichier users.csv introuvable")

def ouvrir():
    global m
    m=uic.loadUi("inte.ui")
    m.charg.clicked.connect(charger)
    m.aj.clicked.connect(creer)
    m.bc.clicked.connect(lire)
    m.bm.clicked.connect(maj)
    m.bs.clicked.connect(supp)
    m.bfd.clicked.connect(filtred_gui)
    m.bfs.clicked.connect(filtres_gui)
    m.bts.clicked.connect(trisal_gui)
    m.btd.clicked.connect(tridep_gui)
    m.brap.clicked.connect(rap_gui)
    m.bexpo.clicked.connect(expo_gui)
    m.bdoub.clicked.connect(doublons_gui)
    m.show()

def valid(idd,nom,prenom,poste,salaire,dep):
    if nom=="" or prenom=="" or poste=="" or dep=="":
        return False
    try:
        s=float(salaire)
        if s<=0:
            return False
    except ValueError:
        return False
    f=open("employes.csv","r")
    x=csv.reader(f,delimiter=";")
    next(x)
    for i in x:
        if len(i)>0 and i[0]==str(idd):
            f.close()
            return False
    f.close()
    return True

def doublons():
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        h=next(x)
        y=list(x)
        f.close()
        vus=[]
        uni=[]
        for i in y:
            if len(i)==0:
                continue
            cle=i[1].lower()+i[2].lower()
            if cle not in vus:
                vus.append(cle)
                uni.append(i)
            else:
                print("doublon détecté:",i[1],i[2])
        f=open("employes.csv","w")
        w=csv.writer(f,delimiter=";")
        w.writerow(h)
        for i in uni:
            w.writerow(i)
        f.close()
        print("doublons supprimés")
    except FileNotFoundError:
        print("Fichier introuvable")

app=QApplication(sys.argv)
cre()
w=uic.loadUi("inter.ui")
w.b1.clicked.connect(auth)
w.show()
sys.exit(app.exec_())