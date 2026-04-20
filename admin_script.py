import boto3
import sys

NOMBRE = "Adrián Razo Mandujano"
MATRICULA = "03050102"

ec2 = boto3.resource('ec2', region_name='us-east-1')

def mostrar_encabezado():
    print("\n" + "="*60)
    print(f"SISTEMA DE ADMINISTRACIÓN AWS - {NOMBRE}")
    print(f"MATRÍCULA: {MATRICULA}")
    print("="*60)

def listar_instancias():
    print("\n--- Listado Global de Instancias ---")
    instancias = list(ec2.instances.all())
    
    if not instancias:
        print("No se encontraron instancias en esta región.")
        return

    print(f"{'ID Instancia':<20} | {'Nombre (Tag)':<25} | {'Estado':<12}")
    print("-" * 65)
    
    for instance in instancias:
        name = "Sin Nombre"
        if instance.tags:
            for tag in instance.tags:
                if tag['Key'] == 'Name':
                    name = tag['Value']
        
        print(f"{instance.id:<20} | {name:<25} | {instance.state['Name']}")

def cambiar_estado(accion):
    instance_id = input(f"\nIngresa el ID de la instancia que deseas {accion}: ").strip()
    try:
        instancia = ec2.Instance(instance_id)
        if accion == "iniciar":
            instancia.start()
            print(f"Comando enviado: Iniciando {instance_id}...")
        elif accion == "detener":
            instancia.stop()
            print(f"Comando enviado: Deteniendo {instance_id}...")
            
    except Exception as e:
        print(f"Error al procesar la solicitud: {e}")

def main():
    while True:
        mostrar_encabezado()
        print("1. Listar todas las instancias")
        print("2. Iniciar una instancia (Start)")
        print("3. Detener una instancia (Stop)")
        print("4. Salir")
        
        opcion = input("\nSelecciona una opción (1-4): ")

        if opcion == '1':
            listar_instancias()
        elif opcion == '2':
            listar_instancias()
            cambiar_estado("iniciar")
        elif opcion == '3':
            listar_instancias()
            cambiar_estado("detener")
        elif opcion == '4':
            print("\nCerrando sesión. ¡Hasta luego, Adrián!")
            sys.exit()
        else:
            print("\nOpción no válida, intenta de nuevo.")

if __name__ == "__main__":
    main()