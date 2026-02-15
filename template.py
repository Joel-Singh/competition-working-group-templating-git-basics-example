file_names = ["chips-and-salsa.html",
         "enchiladas.html", "index.html"]

file_contents = []

for file_name in file_names:
    with open("./src/" + file_name, 'r') as file:
        content = file.read()
        file_contents.append((file_name, content))

header = "Joel's Super Awesome Website™"
footer = "Copyright 2026"

for i in range(len(file_contents)):
    name, content = file_contents[i]
    content = content.replace("{header}", header)
    content = content.replace("{footer}", footer)
    file_contents[i] = (name, content)

for name, content in file_contents:
    with open("./out/" + name, "w") as file_object:
        file_object.write(content)
