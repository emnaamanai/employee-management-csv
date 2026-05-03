import csv
from PyQt5.QtWidgets import *
from PyQt5 import uic
import sys

def charger():
    try:
        f=open("employes.csv",'r')
        x=csv.reader(f,delimiter=";")
        l=["id","nom","prenom","poste","salaire","departement"]
        ok=True
        y=next(x)
        n=0
        for j in range(0,6):
            if(y[j]!=l[j]):
                ok=False
        if ok:
            print("colonnes valides")
        else:
            print("colonnes invalides")
            return
        
        mi=None
        ma=None
        s=0
        for i in x:
            if len(i) == 6:
                try:
                    sal=float(i[4])
                    n+=1
                    if mi is None or sal<mi:
                        mi=sal
                    if (ma is None or sal>ma):
                        ma=sal
                    s =s+ sal
                except ValueError:
                    print("salaire invalide ligne ignorée")
        if n > 0:
            s=s/n
            print("nombre total d'employes:", n)
            print("le salaire minimal=",mi)
            print("le salaire maximal=",ma)
            print("le salaire moyen=",s)
        f.close()  
            
    except FileNotFoundError:
        print("Erreur : le fichier employes.csv n'existe pas")
def creer():
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        y=0
        for i in x:
            if len(i) > 0:
                try:
                    if int(i[0]) > y:
                        y = int(i[0])
                except ValueError:
                    continue
        f.close()
        f=open("employes.csv","a")
        w = csv.writer(f, delimiter=";")
        l=[]
        l.append(y+1)
        l.append(input("nom:"))
        l.append(input("prenom:"))
        l.append(input("poste:"))
        l.append(input("salaire:"))
        l.append(input("departement:"))
        if not valid(y+1, l[1], l[2], l[3], l[4], l[5]):
            f.close()
            return
        w.writerow(l)
        f.close()
        print("Employé ajouté")
    except FileNotFoundError:
        print("Fichier introuvable")
def lire(idd):
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        ok=False
        for i in x:
            if len(i) == 0:
                continue
            if i[0] == idd:
                print(i[1],i[2],i[3],i[4],i[5])
                ok=True
                break
        if(ok==False):
            print("employé intouvable")
            
        f.close()       
    except FileNotFoundError:
        print("Fichier introuvable")
def maj(idd):
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        h=next(x)
        y=list(x)
        f.close()
        f=open("employes.csv","w")
        w=csv.writer(f,delimiter=";")
        w.writerow(h)
        for i in y:
            if len(i) == 0:
                continue
            if(i[0]!=idd):
                w.writerow(i)
            else:
                j=[]
                print("vos modifications:")
                j.append(idd)
                j.append(input("nom:"))
                j.append(input("prenom:"))
                j.append(input("poste:"))
                j.append(input("salaire:"))
                j.append(input("departement:"))
                w.writerow(j)
        f.close()
    except :
        print("Fichier introuvable")
def supp(idd):
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        y=list(x)
        f.close()
        ok=False
        for i in y:
            if i[0]==idd:
                ok=True
                break
        if ok==False:
            print("employé introuvable")
            return
        c=input("confirmer la suppression? (o/n):")
        if c!="o":
            print("suppression annulée")
            return
        f=open("employes.csv","w")
        w=csv.writer(f,delimiter=";")
        for i in y:
            if i[0]!=idd:
                w.writerow(i)
        f.close()
        print("employé supprimé")
    except FileNotFoundError:
        print("Fichier introuvable")
def filtred(dep):
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        y=list(x)
        ok=False
        for i in y:
            if(i[5]==dep):
                print(i[1],i[2],i[3],i[4],i[5])
                ok=True
        if(ok==False):
            print("departement intrrouvable")
        f.close()
        
    except FileNotFoundError:
        print("Fichier introuvable")
def filtres(mn,mx):
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        y=list(x)
        ok=False
        for i in y:
            try:
                if(float(i[4])<=mx and float(i[4])>=mn):
                    print(i[1],i[2],i[3],i[4],i[5])
                    ok=True
            except:
                continue
        if(ok==False):
            print("plage de salaire intrrouvable")
        f.close()
        
    except FileNotFoundError:
        print("Fichier introuvable")
def trisal():
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        y=list(x)
        f.close()
        o=input("croissant ou decroissant? (c/d):")
        n=len(y)
        ok=True
        while ok:
            ok=False
            for j in range(0,n-1):
                if o=="c":
                    if float(y[j][4]) > float(y[j+1][4]):
                        y[j],y[j+1]=y[j+1],y[j]
                        ok=True
                else:
                    if float(y[j][4]) < float(y[j+1][4]):
                        y[j],y[j+1]=y[j+1],y[j]
                        ok=True
            n=n-1
        f=open("employes.csv","w")
        w=csv.writer(f,delimiter=";")
        w.writerow(["id","nom","prenom","poste","salaire","departement"])
        for i in y:
            w.writerow(i)
        f.close()
        print("fichier trié")
    except FileNotFoundError:
        print("Fichier introuvable")
def tridep():
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        y=list(x)
        f.close()
        o=input("croissant ou decroissant c ou d:")
        n=len(y)
        ok=True
        while ok:
            ok=False
            for j in range(0,n-1):
                if o=="c":
                    if (y[j][5]) > (y[j+1][5]):
                        y[j],y[j+1]=y[j+1],y[j]
                        ok=True
                else:
                    if (y[j][5]) < (y[j+1][5]):
                        y[j],y[j+1]=y[j+1],y[j]
                        ok=True
            n=n-1
        f=open("employes.csv","w")
        w=csv.writer(f,delimiter=";")
        w.writerow(["id","nom","prenom","poste","salaire","departement"])
        for i in y:
            w.writerow(i)
        f.close()
        print("fichier trié")
    except FileNotFoundError:
        print("Fichier introuvable")
def expo():
    try:
        f=open("employes.csv","r")
        x=csv.reader(f,delimiter=";")
        h=next(x)
        y=list(x)
        f.close()
        f=open("high_salary.csv",'w')
        w=csv.writer(f,delimiter=";")
        w.writerow(h)
        for i in y:
            if len(i) == 0:
                continue
            if float(i[4]) > 4000:
                w.writerow(i)
        
        f.close()
    except:
        print("Fichier introuvable")
def rap():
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
        for dep in d:
            moy=d[dep]['salaire']/d[dep]['nbre']
            ligne=dep+" : "+"#"*d[dep]['nbre']
            print(ligne)
            print("nombre:",d[dep]['nbre'],"| moyenne:","%.2f"%moy)
            f.write(ligne+"\n")
            f.write("nombre: "+str(d[dep]['nbre'])+" | moyenne: "+"%.2f"%moy+"\n\n")
        f.close()
    except:
        print("Fichier introuvable")
def cre():
    f=open("users.csv","w",newline='')
    w=csv.writer(f,delimiter=";")
    w.writerow(["username","password"])
    w.writerow(["admin","1234"])
    f.close()
def auth():
    try:
        f=open("users.csv","r")
        x=csv.reader(f,delimiter=";")
        next(x)
        users=list(x)
        f.close()
        n=0
        while n<3:
            u=input("username:")
            p=input("password:")
            ok=False
            for i in users:
                if i[0]==u and i[1]==p:
                    ok=True
                    break
            if ok:
                print("accès autorisé")
                log=open("audit.log","a")
                log.write(u+" connecté avec succès\n")
                log.close()
                return True
            else:
                n+=1
                print("identifiants incorrects,essai",n,"/3")
                log=open("audit.log","a")
                log.write(u+" tentative échouée\n")
                log.close()
        print("compte verrouillé")
        log=open("audit.log","a")
        log.write(u+" compte verrouillé\n")
        log.close()
        return False
    except FileNotFoundError:
        print("fichier users.csv introuvable")
        return False
def valid(idd, nom, prenom, poste, salaire, dep):
    if nom=="" or prenom=="" or poste=="" or dep=="":
        print("champs obligatoires manquants")
        return False
    try:
        s=float(salaire)
        if s<=0:
            print("salaire doit etre positif")
            return False
    except ValueError:
        print("salaire invalide")
        return False
    f=open("employes.csv","r")
    x=csv.reader(f,delimiter=";")
    next(x)
    for i in x:
        if len(i)>0 and i[0]==str(idd):
            print("id deja existant")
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
cre()
if auth():
    charger()
    creer()
    x=input("id:")
    lire(x)
    maj(x)
    expo()
    rap()
    doublons()
