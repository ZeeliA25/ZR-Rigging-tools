#--------------------------------------------------------------#
#                        ZR Mirror                             #
#                     Author : ZeeliA                          #
#              v.2026-04-23-001/Maya 2023.3.1                  #
#--------------------------------------------------------------#

import maya.cmds as cmds

from ZR_nameCon import *
from ZR_controller_shapes import *

#---------------------------------------------------------------
# Function : Mirroring a controller
#---------------------------------------------------------------

def ZR_mirror(obj) :  
    
    name_split = obj.split("_")
    side = name_split[0]
    name = name_split[1]
    
    if side == "L" :
        new_side = "R"
        new_colour = 13
        
    elif side == "R":
        new_side = "L"
        new_colour = 6
           
    new_controller = cmds.duplicate(obj, rc = True)
    new_controller = cmds.rename(new_controller[0], ZR_nameCon(new_side, name, "controller"))
    new_group = cmds.group(em = True, n = ZR_nameCon(new_side, name, "group"))
    cmds.matchTransform(new_group, new_controller)
    cmds.parent(new_controller, new_group)

    new_children = cmds.listRelatives(new_controller, ad= True, typ = "transform")
    
    print(new_children)
    
    if new_children == None :
        pass
    
    elif len(new_children) >= 1:
        for each in new_children :
            cmds.delete(each)

            
    attributes_list = cmds.deleteAttr(new_controller, q = True)
    
    if attributes_list != None :
        
        for each in attributes_list :
            
            if each == "GLOBAL":
                cmds.setAttr(f"{new_controller}.GLOBAL", lock = 0)
                cmds.deleteAttr(new_controller, at = "GLOBAL")
                
            else :
                cmds.deleteAttr(new_controller, at = each)  
    
    obj_children = cmds.listRelatives(new_controller, ad = True)
    obj_shape = obj_children[0]   
    
    cmds.setAttr(f"{obj_shape}.overrideColor", new_colour)

    orient_group = cmds.group(empty = True, n = ZR_nameCon(new_side, f"{name}Orient", "group"))
    cmds.parent(new_group, orient_group)
    cmds.setAttr(f"{orient_group}.scaleX", -1)
    
    if cmds.objExists("CONTROLLERS") == 1 :

        cmds.parent(orient_group, "CONTROLLERS")

    return(new_controller, new_group)

#---------------------------------------------------------------
# Function : Mirroring selected controllers
#---------------------------------------------------------------

def mirror_selection():
    
    sel = cmds.ls(sl = True)

    for each in sel :
        ZR_mirror(each)
    
    