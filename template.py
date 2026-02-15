file_names = ["chips-and-salsa.html",
         "enchiladas.html", "index.html"]

file_contents = []

for file_name in file_names:
    with open("./src/" + file_name, 'r') as file:
        content = file.read()
        file_contents.append((file_name, content))

print(file_contents)
