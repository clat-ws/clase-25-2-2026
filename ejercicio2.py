#estoy sufriendo con el bucle While y los contadoress
password = "sesamo"
attempt = ""
print("Tienes que ingresar la contraseña correcta!")

while attempt != password:
    attempt = input("Ingresa la contraseña acá: ")
    if attempt != password:
        print("Intente denuevo")
    
