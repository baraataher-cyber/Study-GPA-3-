import json,shutil,os
F=json.load(open('/tmp/files.json'))
OUT='/downloads/study-hub'
def put(key,sub,name=None):
    f=F[key]; ext=os.path.splitext(f['path'])[1]
    dest=f"files/{sub}/{name}{ext}"
    os.makedirs(f"{OUT}/files/{sub}",exist_ok=True)
    shutil.copy(f['path'],f"{OUT}/{dest}")
    return dest
def L(n,title,html=None,pdf=None):
    return {"n":n,"title":title,"html":html or [],"pdf":pdf or []}
def lk(label,url): return {"label":label,"url":url}
subjects=[]
# OOP
s="oop"
subjects.append({"id":s,"en":"OOP (C++)","ar":"البرمجة الكائنية","note":"","lectures":[
 L(1,"Lecture 1",pdf=[lk("PDF",put("oop-l1",s,"lec1"))]),
 L(2,"Lecture 2",pdf=[lk("PDF",put("oop-l2",s,"lec2"))]),
 L(3,"Lecture 3",pdf=[lk("PDF",put("oop-l3",s,"lec3"))]),
 L(4,"Lecture 4",pdf=[lk("PDF",put("oop-l4",s,"lec4"))]),
 L(5,"Lecture 5",pdf=[lk("PDF",put("oop-l5",s,"lec5"))]),
 L(6,"Lecture 6")],
 "extras":[
 {"title":"Practice: 30-program checklist","html":[lk("HTML",put("oop-chk-html",s,"checklist-30-programs"))],"pdf":[lk("PDF",put("oop-chk-pdf",s,"checklist-30-programs"))]},
 {"title":"6 doctor-style questions","html":[lk("HTML",put("oop-q6",s,"six-questions"))],"pdf":[]},
 {"title":"Section programs","html":[],"pdf":[lk("PDF",put("oop-prog-pdf",s,"oop-programs")),lk("Answers (TXT)",put("oop-ans",s,"oop-programs-answers"))]}]})
# Web
s="web"
subjects.append({"id":s,"en":"Programming 2 (Web)","ar":"برمجة 2 (ويب)","note":"Practical Dec 19","lectures":[
 L(n,f"Lecture {n}",pdf=[lk("PDF",put(f"web-l{n}",s,f"lec{n}"))]) for n in range(1,7)]+[L(7,"Lecture 7")],
 "extras":[
 {"title":"Interactive summary (all lectures, with quizzes)","html":[lk("HTML",put("web-summary",s,"interactive-summary"))],"pdf":[]},
 {"title":"Practical revision with solutions","html":[lk("With previews",put("web-rev1",s,"revision-solutions-with-previews")),lk("Light",put("web-rev2",s,"revision-solutions"))],"pdf":[]},
 {"title":"Practical checklist","html":[lk("HTML",put("web-chk",s,"practical-checklist"))],"pdf":[]}]})
# Discrete
s="discrete"
subjects.append({"id":s,"en":"Discrete Structure","ar":"الرياضيات المنفصلة","note":"Oral Wednesday Dec 9 (Ch 1-2)","lectures":[
 L(1,"Chapter 1",html=[lk("Full oral review",put("ds-full",s,"oral-full-review-ch1-2"))],pdf=[lk("PDF",put("ds-ch1",s,"chapter1"))]),
 L(2,"Chapter 2",html=[lk("PACER offline",put("ds-pacer2",s,"ch2-pacer-offline")),lk("Chapter explanation",put("ds-ch2-offline",s,"ch2-explanation"))],pdf=[lk("PDF",put("ds-ch2",s,"chapter2"))]),
 L(3,"Chapter 3")],
 "extras":[
 {"title":"Oral exam: full review, Ch 1-2 (83 MCQ + mock)","html":[lk("HTML",F and "files/discrete/oral-full-review-ch1-2.html")],"pdf":[lk("PDF with lectures",put("ds-rev-pdf",s,"oral-review-with-lectures"))]},
 {"title":"Oral practice","html":[lk("HTML",put("ds-practice",s,"oral-practice"))],"pdf":[]}]})
# OS
s="os"
subjects.append({"id":s,"en":"Operating System","ar":"نظم التشغيل","note":"","lectures":[
 L(1,"Lecture 1",pdf=[lk("PDF",put("os-l1",s,"lec1"))]),
 L(2,"Lecture 2",pdf=[lk("PDF",put("os-l2",s,"lec2"))]),
 L("3-4","Lectures 3 and 4",pdf=[lk("PDF",put("os-l34",s,"lec3-4"))]),
 L(5,"Lecture 5: Threads",pdf=[lk("PDF",put("os-l5t",s,"lec5-threads"))]),
 L(6,"Lecture 5/6: CPU Scheduling",pdf=[lk("PDF",put("os-l5c",s,"lec5-cpu-scheduling"))]),
 L(7,"Process Synchronization")],
 "extras":[
 {"title":"PACER offline site (lectures 1-6, quiz, summaries)","html":[lk("HTML",put("os-pacer",s,"pacer-offline"))],"pdf":[]},
 {"title":"Full review L1-L6 (120 MCQ, essay questions)","html":[lk("HTML",put("os-review",s,"full-review-l1-l6"))],"pdf":[]}]})
# DB
s="db"
subjects.append({"id":s,"en":"Database Management","ar":"قواعد البيانات","note":"","lectures":[
 L(1,"Lecture 1",pdf=[lk("PDF",put("db-l1",s,"lec1"))]),
 L(2,"Lecture 2",pdf=[lk("PDF",put("db-l2",s,"lec2"))]),
 L("3-4","Lectures 3 and 4 (DDL)",pdf=[lk("PDF",put("db-l34",s,"lec3-4-ddl"))]),
 L("5-6","Lectures 5 and 6 (DML)",pdf=[lk("PDF",put("db-l56",s,"lec5-6-dml"))])],"extras":[]})
# Network
s="network"
subjects.append({"id":s,"en":"Computer Network","ar":"شبكات الحاسب","note":"","lectures":[
 L(n,f"Lecture {n}",pdf=[lk("PDF",put(f"net-l{n}",s,f"lec{n}"))]) for n in range(1,10)],
 "extras":[{"title":"Story of lectures 5 and 6 (subnetting, quiz, calculator)","html":[lk("HTML",put("net-story-html",s,"story-l5-l6"))],"pdf":[lk("PDF",put("net-story-pdf",s,"story-l5-l6"))]}]})
# attach story html to L5/L6 too
for l in subjects[-1]["lectures"]:
    if l["n"] in (5,6): l["html"]=[lk("Story L5+L6","files/network/story-l5-l6.html")]
json.dump({"title":"Study Hub","owner":"Baraa","updated":"2026-12-06","subjects":subjects},open(f"{OUT}/manifest.json","w"),ensure_ascii=False,indent=1)
