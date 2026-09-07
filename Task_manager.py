import json
#from tabulate import tabulate
import pprint
#Global variables
import os
import subprocess
#console functions
List_Of_Tasks =[]


# Guardar en archivo .json al ejecutar EXIT
def save_tasks(filename="tasks.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(List_Of_Tasks, f, ensure_ascii=False, indent=4) 
# Recuperar desde archivo .json
def load_tasks(filename="tasks.json"):
    global List_Of_Tasks
    try:
        with open(filename, "r", encoding="utf-8") as f:
            List_Of_Tasks = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        List_Of_Tasks = [] # si no existe el archivo, empezamos con lista vacía

load_tasks()

#Menu of options
def menu():
    Console_clear()
    print(''' 
                   TASK MANAGER
          MENU
          1. ADD TASK
          2. VIEW TASKS
          3. COMPLETE TASK
          4. EDIT TASK
          5. DELETE TASK
          6. EXIT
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
    match status:
        case 1:
            Add_task()
            save_tasks()
            input('para volver a menu ingrese cualquier cosa')
            menu()
        case 2:
            View_tasks()
            input('para volver a menu ingrese cualquier cosa')
            menu()
        case 3:
            Complete_task()
            save_tasks()
            input('para volver a menu ingrese cualquier cosa')
            menu()
        case 4:
            Edit_task()
            save_tasks()
            input('para volver a menu ingrese cualquier cosa')
            menu()
        case 5:
            Delete_task()
            save_tasks()
            input('para volver a menu ingrese cualquier cosa')
            menu()
        case 6:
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

def Console_clear():
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True, check=False)

#print(List_Of_Tasks)
menu()
load_tasks()
save_tasks()
#GitHub connected successfully