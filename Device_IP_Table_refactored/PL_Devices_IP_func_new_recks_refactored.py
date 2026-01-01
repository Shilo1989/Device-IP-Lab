'''
Created By: Shilo Levavi 13/1/22

The following script is intended to associate PL product by IP with its owner's name
'''
from time import sleep, time
#from os import listdir, mkdir
import os
import tempfile
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for
#import requests
import webbrowser
from collections import namedtuple
import json
from pyscripts.Find_Cli.Finding_CliPort_thread_mapping import Cli_Mapping

# IP_Dict = {"20.0.1.158" : "Yoni",
#            "20.0.1.159" : "Shilo"}

#dami_dict = {"people": [{"IP": "20.0.1.154", "Name": "Yoni"}, {"IP": "20.0.1.155", "Name": "Shilo"}]}

#file1 = open ('IP_data.json', "a")
    # Reading from file
# with open('C:\\GitLab_new\\automation\\pyscripts\\Tests\\Shilo\\Device_IP_Table\\IP_data.json') as file1: # try to open file for editing, without override data
#     IP_Dict = json.load(file1)

# print(IP_Dict)

# def dropdown():
#     colours = ['Haim', 'Yoni', 'Dima', 'Shilo']
#     return render_template('Device_IP.html', colours=colours)
Port_number = 5000
LOCAL_HOST = f'http://127.0.0.1:{Port_number}/'

Browser_Lcl_Hst = webbrowser.open(LOCAL_HOST)

print("Start script")

directory = os.getcwd() #to get the current working directory
print(directory)
#print (__file__[:-3])
#Json_IP_loc = directory +'\\IP_data_more.json'
Json_IP_loc = os.path.join(os.path.dirname(__file__), 'IP_data_more_list_new_recks.json')



def atomic_write(path, data_dict):
    d = os.path.dirname(path) or "."
    fd, tmp = tempfile.mkstemp(dir=d, prefix=".tmp_devices_", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data_dict, f, indent=4)
        os.replace(tmp, path)
    finally:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except OSError:
            pass
app = Flask(__name__)
app.config["DEBUG"] = True


def Update_IP(line_num= None, pl_product='None'):
    with open(Json_IP_loc) as json_file:
        IP_Dict = json.load(json_file)
        # Bounds check
        if not isinstance(line_num, int):
            raise ValueError("line_num must be int")
        max_len = len(IP_Dict['Devices'][pl_product]["Box_List"])
        if line_num < 0 or line_num >= max_len:
            raise IndexError(f"line_num {line_num} out of range (0..{max_len-1})")
        key_IP = IP_Dict['Devices'][pl_product]["Box_List"][line_num]["Device_IP"] # need it only for print it later
        key_product = IP_Dict['Devices'][pl_product]["Name"] # need it only for print it later
        key_owner = IP_Dict['Devices'][pl_product]["Box_List"][line_num]

        name_line = request.form.get(f'name_{line_num}') # The new selected owner
        #print(name_line)
        
        print(f'Setting IP {key_IP} in product {key_product} to owner name {name_line} !!!')
        key_owner.update({"Owner":name_line}) #method to update dictionary value by key- key_ip
        
    atomic_write(Json_IP_loc, IP_Dict) # after updating the dict with the new value- name, dump it again to the file as json
    
    print("Now the new updated devices dictionary is:")
    print(IP_Dict['Devices'])
    #return IP_Dict

def Update_cli():
    with open(Json_IP_loc) as json_file: # try to open file for editing, without override data
        IP_Dict = json.load(json_file) # open json file and convert it to dict in order to update values there
        
        Dict_cli_result = Cli_Mapping()
        '''
        Dict_cli_result = {'20.0.1.25': ('20.0.5.1', 2001), '20.0.1.133': ('20.0.5.7', 2002), '20.0.1.164': ('20.0.5.8', 2003), '20.0.1.154': ('20.0.5.8', 2008), '20.0.8.20': ('20.0.5.11', 2002), '20.0.8.16': ('20.0.5.7', 2003), '20.0.1.137': ('20.0.5.8', 2003), '20.0.1.155': ('20.0.5.9', 2004), '20.0.8.21': ('20.0.5.11', 2003), '20.0.1.211': ('20.0.5.7', 2004), '20.0.1.104': ('20.0.5.8', 2004), '20.0.1.157': ('20.0.5.9', 2005), '20.0.1.235': ('20.0.5.8', 2005), '20.0.8.22': ('20.0.5.11', 2005), '20.0.1.202': ('20.0.5.7', 2006), '20.0.1.173': ('20.0.5.11', 2006), '20.0.1.158': ('20.0.5.9', 2008), '20.0.8.23': ('20.0.5.11', 2007), '20.0.1.144': ('20.0.5.9', 2009), '20.0.1.240': ('20.0.5.11', 2008), '20.0.1.241': ('20.0.5.9', 
        2010), '20.0.7.200': ('20.0.5.11', 2009), '20.0.8.15': ('20.0.5.7', 2011), '20.0.1.143': ('20.0.5.9', 2015), '20.0.8.24': ('20.0.5.11', 2011), '20.0.1.203': ('20.0.5.7', 2012), 
        '20.0.1.12': ('20.0.5.6', 2022), '20.0.1.11': ('20.0.5.6', 2003), '20.0.1.201': ('20.0.5.7', 2014), '20.0.1.141': ('20.0.5.9', 2016), '20.0.1.182': ('20.0.5.8', 2008), '20.0.1.172': ('20.0.5.10', 2004), '20.0.1.145': ('20.0.5.10', 2005), '20.0.1.100': ('20.0.5.6', 2006), '20.0.1.171': ('20.0.5.10', 2006), '20.0.8.17': ('20.0.5.6', 2007), '20.0.1.138': 
        ('20.0.5.6', 2009), '20.0.1.139': ('20.0.5.10', 2010), '20.0.1.39': ('20.0.5.6', 2013), '20.0.1.184': ('20.0.5.8', 2012), '20.0.1.186': ('20.0.5.8', 2011), '20.0.1.140': ('20.0.5.10', 2013), '20.0.1.193': ('20.0.5.10', 2015)}
        '''
        sleep(10)
        
        print(Dict_cli_result)
        #print(len(Dict_cli_result))
        
        value_cli_time = time() # Get the timestamp when the cli updated occured
        #print(key_cli_time)
        IP_Dict.update({"Cli_Timestamp": value_cli_time})

        Num_of_Devices = len(IP_Dict['Devices'])
        for D in range(Num_of_Devices):
            Num_of_Boxes = len(IP_Dict['Devices'][D]["Box_List"])
            for B in range(Num_of_Boxes):
                Box_data = IP_Dict['Devices'][D]["Box_List"][B] # Any device from the Box_List has its oun dictionary with all the data
                key_IP = Box_data["Device_IP"] # The IP number itself inside the Box_data dict
                print(key_IP)
                
                if key_IP in Dict_cli_result:
                    Box_data.update({"Cli_Host":Dict_cli_result[key_IP][0]}) # Update the Cli data in the Box_data dict with the retrieved data from cli_Mapping - H
                    Box_data.update({"Cli_Port":Dict_cli_result[key_IP][1]}) # Update the Cli data in the Box_data dict with the retrieved data from cli_Mapping - P
                else:
                    Box_data.update({"Cli_Host": "None"})
                    Box_data.update({"Cli_Port": "None"})

    atomic_write(Json_IP_loc, IP_Dict) # after updating the dict with the new value- name, dump it again to the file as json
    
    #print("Now the new updated devices dictionary is:")
    #print(IP_Dict['Devices'])
    #return IP_Dict

def Update_Viavi(line_num= None, viavi_slot='None'):
    with open(Json_IP_loc) as json_file: # try to open file for editing, without override data
        IP_Dict = json.load(json_file) # open json file and convert it to dict in order to update values there
        
        key_Port = IP_Dict['Viavi'][viavi_slot]["Slot_List"][line_num%10]["Port"] # need it only for print it later
        key_Slot = IP_Dict['Viavi'][viavi_slot]["Name"] # need it only for print it later
        key_owner = IP_Dict['Viavi'][viavi_slot]["Slot_List"][line_num%10]

        name_line = request.form.get(f'viavi_{line_num}') # The new selected owner
        #print(name_line)
        
        print(f'Setting Viavi port {key_Port} in slot {key_Slot.split("_")[-1]} to owner name {name_line} !!!')
        key_owner.update({"Owner":name_line}) #method to update dictionary value by key- key_ip

    atomic_write(Json_IP_loc, IP_Dict) # after updating the dict with the new value- name, dump it again to the file as json
    
    print("Now the new updated viavi dictionary is: ")
    print(IP_Dict['Viavi'])
    #return IP_Dict
def Update_Veex(line_num= None, veex_slot='None'):
    with open(Json_IP_loc) as json_file: # try to open file for editing, without override data
        IP_Dict = json.load(json_file) # open json file and convert it to dict in order to update values there
        
        key_Port = IP_Dict['Veex'][veex_slot]["Slot_List"][line_num%10]["Port"] # need it only for print it later
        key_Slot = IP_Dict['Veex'][veex_slot]["Name"] # need it only for print it later
        key_owner = IP_Dict['Veex'][veex_slot]["Slot_List"][line_num%10]

        name_line = request.form.get(f'veex_{line_num}') # The new selected owner
        #print(name_line)
        
        print(f'Setting Veex port {key_Port} in slot {key_Slot.split("_")[-1]} to owner name {name_line} !!!')
        key_owner.update({"Owner":name_line}) #method to update dictionary value by key- key_ip

    atomic_write(Json_IP_loc, IP_Dict) # after updating the dict with the new value- name, dump it again to the file as json
    
    print("Now the new updated veex dictionary is: ")
    print(IP_Dict['Veex'])
    #return IP_Dict

def Update_Polatis(line_num= None, polatis_slot=None):
    with open(Json_IP_loc) as json_file: # try to open file for editing, without override data
        IP_Dict = json.load(json_file) # open json file and convert it to dict in order to update values there
        
        key_Port = IP_Dict['Polatis'][polatis_slot]["Port_List"][line_num]["Port"] # need it only for print it later
        key_owner = IP_Dict['Polatis'][polatis_slot]["Port_List"][line_num]
        
        name_line = request.form.get(f'polatis_{line_num}') # The new selected owner
        #print(name_line)

        print(f'Setting port {key_Port} to owner name {name_line} !!!')
        key_owner.update({"Owner":name_line}) #method to update dictionary value by key- key_ip

    atomic_write(Json_IP_loc, IP_Dict) # after updating the dict with the new value- name, dump it again to the file as json
    
    print("Now the new updated Polatis dictionary is: ")
    print(IP_Dict['Polatis'])
    #return IP_Dict


@app.route("/", methods=['POST'])
def index():
    print("\nHelllllo we have got new POST request to change Device IP owner's name !!!!!!")
    print(f"Method is: \n{request.method}")
 
    #if request.method == 'POST':
       
    #Cli_mapping Host and Ports
    if request.form.get('refresh_cli'):
        my_value = request.form.get("refresh_cli") 
        print(f"The Submit button is {my_value}")
        IP_Dict = Update_cli()
        
    # Devices table
    elif request.form.get('Submit_2000M'):
        my_value = request.form.get("Submit_2000M") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_IP func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_IP(line_num = int(my_value.split("_")[-1]), pl_product = 0)
    
    elif request.form.get('Submit_2000ADS'):
        my_value = request.form.get("Submit_2000ADS") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_IP func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_IP(line_num = int(my_value.split("_")[-1]), pl_product = 1)

    elif request.form.get('Submit_1000TE'):
        my_value = request.form.get("Submit_1000TE") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_IP func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_IP(line_num = int(my_value.split("_")[-1]), pl_product = 2)

    elif request.form.get('Submit_2000T'):
        my_value = request.form.get("Submit_2000T") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_IP func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_IP(line_num = int(my_value.split("_")[-1]), pl_product = 3)

    elif request.form.get('Submit_4000T'):
        my_value = request.form.get("Submit_4000T") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_IP func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_IP(line_num = int(my_value.split("_")[-1]), pl_product = 4)

    elif request.form.get('Submit_4000M'):
        my_value = request.form.get("Submit_4000M") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_IP func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_IP(line_num = int(my_value.split("_")[-1]), pl_product = 5)
    
    elif request.form.get('Submit_4000G'):
        my_value = request.form.get("Submit_4000G") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_IP func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_IP(line_num = int(my_value.split("_")[-1]), pl_product = 6)


    # Viavi Generator tables by slots 
    elif request.form.get('Submit_slot_2'):
        my_value = request.form.get("Submit_slot_2") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_Viavi func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_Viavi(line_num = int(my_value.split("_")[-1]), viavi_slot=0)

    elif request.form.get('Submit_slot_3'):
        my_value = request.form.get("Submit_slot_3") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_Viavi func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_Viavi(line_num = int(my_value.split("_")[-1]), viavi_slot = 1)

    elif request.form.get('Submit_slot_4'):
        my_value = request.form.get("Submit_slot_4") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_Viavi func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_Viavi(line_num = int(my_value.split("_")[-1]), viavi_slot = 2)

    elif request.form.get('Submit_slot_5'):
        my_value = request.form.get("Submit_slot_5") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_Viavi func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_Viavi(line_num = int(my_value.split("_")[-1]), viavi_slot = 3)

    elif request.form.get('Submit_slot_6'):
        my_value = request.form.get("Submit_slot_6") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_Viavi func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_Viavi(line_num = int(my_value.split("_")[-1]), viavi_slot = 4)
    
    elif request.form.get('Submit_slot_7'):
        my_value = request.form.get("Submit_slot_7") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_Viavi func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_Viavi(line_num = int(my_value.split("_")[-1]), viavi_slot = 5)

    elif request.form.get('Submit_veex_slot_3'):
        my_value = request.form.get("Submit_veex_slot_3") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_Viavi func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_Veex(line_num = int(my_value.split("_")[-1]), veex_slot = 0)

    # Polatis tables by ports
    elif request.form.get('Submit_Polatis'):
        my_value = request.form.get("Submit_Polatis") # Get the value from the input type name- Submit in order to know which button(value) was clicked and send it to the Update_Viavi func
        print(f"The Submit button value is {my_value}")
        IP_Dict = Update_Polatis(line_num = int(my_value.split("_")[-1]), polatis_slot = 0)

    #return render_template('Device_IP_js_cli.html', json_test= json.dumps(IP_Dict))
    #return redirect(url_for('Get_form', json_test= json.dumps(IP_Dict))) # if using it with parameter json_test, this will print all the data in the url line
    return redirect(url_for('Get_form'))


@app.route("/", methods=['GET'])
def Get_form():

    print("\nHelllllo we have got new GET request to the page !!!!!!")
    print(f"Method is: \n{request.method}")

    #if request.method == 'GET':
    #print("No Post Back Call for GET method!!")
    with open(Json_IP_loc) as json_file: # try to open file for editing, without override data
            IP_Dict = json.load(json_file) # open json file and convert it to dict in order to update values there
            #print(IP_Dict)
            #print(IP_Dict["Devices"][0])
            
    return render_template('Device_IP_js_cli_new_recks_dynamic.html', json_test= json.dumps(IP_Dict))
        


@app.route("/alpha", methods=['GET']) #HTML page for only show the data, without POST requests
def show_devices():

    print("\nNew request to show formal Device IP owner's name !!!!!!")
    print(f"Method is: \n{request.method}")
    
    #if request.method == 'GET':
    with open(Json_IP_loc) as json_file: # try to open file for editing, without override data
            IP_Dict = json.load(json_file) # open json file and convert it to dict in order to update values there
            
    return render_template('Device_IP_formal_jsonify_new_recks_dynamic.html', json_test= json.dumps(IP_Dict))

if __name__ == "__main__":
    #app.run()
    app.run(host="0.0.0.0", debug=True, port=Port_number, use_reloader=False)
    #app.run(host="localhost", port=8000, threaded=True)



@app.route("/healthz", methods=['GET'])
def healthz():
    return {"ok": True}
