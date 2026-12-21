import json
import difflib
inp = input("You: ")
inp=inp.strip().lower()
words = inp.split()
li = ["quit","bye","exit"]
with open("sample_faq.json") as f:
    data=json.load(f)
faqs = data["faqs"]
faqs1 = ["hours", "open", "close", "time", "timing", "available", "weekend", "schedule"]
faqs2 = ["submit", "internship", "project", "upload", "send", "share", "hand in", "github", "repo", "link"]
faqs3 = ["certificate", "receive", "get", "issued", "ready", "download", "review", "when", "long"]
greet = ["hello","hi","hey","good morning","good afternoon"]
while True:
    if inp in li:
        break
    found = False
    for str1 in faqs1:
        if str1 in inp:
            print("Bot: "+faqs[0]["answer"])
            found = True
            break
    for str2 in faqs2: 
        if str2 in inp:
            print("Bot: "+faqs[1]["answer"])
            found = True
            break
    for str3 in faqs3:
        if str3 in inp:
            print("Bot: "+faqs[2]["answer"])
            found = True
            break
    for grt in greet:
        if grt in inp:
            print("Bot: "+grt)
            found = True
            break
    for word2 in words:
        matches = difflib.get_close_matches(word2,faqs1,cutoff=0.8)
        if matches:
            print("Bot: "+faqs[0]["answer"])
            found = True
            break
    for word3 in words:
        matches = difflib.get_close_matches(word3,faqs2,cutoff=0.8)
        if matches:
            print("Bot: "+faqs[1]["answer"])
            found = True
            break
    for word4 in words:
        matches = difflib.get_close_matches(word4,faqs3,cutoff=0.8)
        if matches:
            print("Bot: "+faqs[2]["answer"])
            found =True
            break
    for word5 in words:
        matches = difflib.get_close_matches(word5,greet,cutoff=0.8)
        if matches:
            print("Bot: Hello! How can I help?")
            found =True
            break
    if found == False:
        print("Bot: Sorry, I don't have an answer for that yet.")
    inp = input("You: ")
    inp=inp.strip().lower()
    words = inp.split()
