words = ["donkey","like","alok"]
with open("name.txt","r") as f:
    content = f.read()
    for word in words:
       content = content.replace(word,"#"*len(word))

with open("name.txt","w") as f:
    f.write(content)