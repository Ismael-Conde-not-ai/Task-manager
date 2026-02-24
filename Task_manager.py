import json
#from tabulate import tabulate
import pprint
#Global variables
List_Of_Tasks =[]

# Guardar en archivo .txt al ejecutar EXIT
def save_tasks(filename="tasks.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(List_Of_Tasks, f, ensure_ascii=False, indent=4) 
# Recuperar desde archivo .txt
def load_tasks(filename="tasks.txt"):
    global List_Of_Tasks
    try:
        with open(filename, "r", encoding="utf-8") as f:
            List_Of_Tasks = json.load(f)
    except FileNotFoundError:
        List_Of_Tasks = [] # si no existe el archivo, empezamos con lista vacía

load_tasks()

#Menu of options
def menu():
    print(''' 
                   TASK MANAGER
          MENU
          1. ADD TASK
          2. VIEW TASKS
          3. COMPLETE TASK
          4. EDIT TASK
          5. DELETE TASK
          6. SAVE TASK
          7. EXIT
          ''')
    valid_option = True
    Option_user=0
    while valid_option:
        try:
            Option_user = int(input('INGRESE SU OPCIÓN --->'))
            valid_option = False
        except ValueError:
            print('invalid option... try again')
    Task_functions(Option_user)
#Select functions
def Task_functions(status):
    dumb_value = "Dumb"
    match status:
        case 1:
            Add_task()
            dumb_value=str(input('para volver a menu ingrese cualquier cosa'))
            menu()
        case 2:
            View_tasks()
            dumb_value=str(input('para volver a menu ingrese cualquier cosa'))
            menu()
        case 3:
            Complete_task()
            dumb_value=str(input('para volver a menu ingrese cualquier cosa'))
            menu()
        case 4:
            Edit_task()
            dumb_value=str(input('para volver a menu ingrese cualquier cosa'))
            menu()
        case 5:
            Delete_task()
            dumb_value=str(input('para volver a menu ingrese cualquier cosa'))
            menu()
        case 6:
            save_tasks()
            print('tareas guardadas')
            dumb_value=str(input('para volver a menu ingrese cualquier cosa'))
            print(dumb_value)#este valor tonto no me gusta que se podria hacer? esperanding respuesta
            menu()
        case 7:
            save_tasks()
            print('Bye Bye')
            


''' Esta parte del codigo es de add task y modifica lista de tareas'''
#Aqui agregamos las tareas
def Add_task():
    taskForDict=input('Ingrese su tarea--->')
    TaskDict = task_dict(taskForDict)
    global List_Of_Tasks 
    List_Of_Tasks = list_tasks(TaskDict, List_Of_Tasks)

#convertimos la entrada a un dictionary varables globales
def task_dict(vTask):
    D={'Task':vTask,
       'Status':'PENDING'}
    return D

#Gestiona una lista de tareas
def list_tasks(T,Tlist):
    Tlist.append(T)
    return Tlist

''' Aqui para ver la lista de task'''
def View_tasks():
    pprint.pprint(List_Of_Tasks)

''' Para seleccionar las tareas y darles a completado'''
def Complete_task():
    global List_Of_Tasks
    for v,w in enumerate(List_Of_Tasks):
        print(v,w)
    stado=int(input('Cual tarea se completo?--->'))
    List_Of_Tasks[stado]['Status']= 'Complete'

''' Para MOodificar uan tarea'''
def Edit_task():
    global List_Of_Tasks
    for v,w in enumerate(List_Of_Tasks):
        print(v,w)
    stado=int(input('Cual tarea se modificar?--->'))
    List_Of_Tasks[stado]['Task']= input('ingrese tarea--->')

''' Aqui para borrar tarea'''
def Delete_task():
    global List_Of_Tasks
    for v,w in enumerate(List_Of_Tasks):
        print(v,w)
    stado=int(input('Cual tarea desea borrar?--->'))
    r=List_Of_Tasks.pop(stado)
    print(f"La tarea removida es: {r}")

#print(List_Of_Tasks)
menu()
save_tasks()
#GitHub connected successfully