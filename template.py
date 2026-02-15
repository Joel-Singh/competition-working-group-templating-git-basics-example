file_names = ["./src/chips-and-salsa.html",
         "./src/enchiladas.html", "./src/index.html"]

file_contents = []

for file_name in file_names:
    with open(file_name, 'r') as file:
        content = file.read()
        file_contents.append((file_name, content))

print(file_contents)
