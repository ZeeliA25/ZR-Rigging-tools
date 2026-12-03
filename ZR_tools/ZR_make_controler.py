#--------------------------------------------------------------#
#                     ZR Make Controller                       #
#                     Author : ZeeliA                          #
#              v.2026-02-06-001/Maya 2023.3.1                  #
#--------------------------------------------------------------#

import maya.cmds as cmds

from ZR_nameCon import *
from ZR_controller_shapes import *


#---------------------------------------------------------------
# Function : Creating a controller
#---------------------------------------------------------------

def ZR_make_controler(object, shape, name, size) :
    
    # Fetch character size
    mainCtrl = ZR_nameCon("", "main", "controller")    
    if cmds.objExists(mainCtrl) == 1 :
        basic_size = cmds.getAttr(f"{mainCtrl}.GEO_SIZE")

    if size == 0 :
        size = basic_size
 
    # Create controller
    ctrlBase = chosen_shape(shape)
    
    # Re-size the controller

    cmds.setAttr(f"{ctrlBase}.scaleX", size)
    cmds.setAttr(f"{ctrlBase}.scaleY", size)
    cmds.setAttr(f"{ctrlBase}.scaleZ", size)
    cmds.makeIdentity(ctrlBase, a = True)
    cmds.matchTransform(ctrlBase, object)

    # Create controller's offset group
    grpBase = cmds.group(empty = True)
    
    # MatchTransform group on the chosen object
    cmds.matchTransform(grpBase, object)
    cmds.parent(ctrlBase, grpBase)
    
    # Find controller's shape
    ctrlShape = cmds.listRelatives(ctrlBase, shapes=1)

    # Enable display override
    cmds.setAttr(f"{ctrlShape[0]}.overrideEnabled", 1)

    # Check for joint label and rename
    if name != "" :
        obj_name = name
        
    else :
            
        if cmds.objectType(object) == "joint":
            
            if (cmds.objectType(object) == "joint" and cmds.getAttr(f"{object}.type") != 0):
                obj_name = cmds.getAttr(f"{object}.otherType")
    
        else : 
            obj_name = object
   
    # Find X position of the controller
    spacePosition = cmds.xform(grpBase, query=1, translation=1, worldSpace=1)
    side = ""
        
    # If X is positive, overrideColor = 6 (Blue)
    if spacePosition[0] > 0.01 :
        cmds.setAttr(f"{ctrlShape[0]}.overrideColor", 6)
        side = "left"
    
    # If X is negative, overrideColor = 13 (Red)
    elif spacePosition[0] < -0.01 :
        cmds.setAttr(f"{ctrlShape[0]}.overrideColor", 13)
        side = "right"
        
    # Else, overrideColor = 17 (Yellow)
    else :
        cmds.setAttr(f"{ctrlShape[0]}.overrideColor", 17)
        side = "center"
    
    # If "CONTROLLERS" group exists, store controller
    if cmds.objExists("CONTROLLERS") == 1 :
        cmds.parent(grpBase, "CONTROLLERS")

    # Rename the controller and group accordingly
    
    ctrl = cmds.rename(ctrlBase, ZR_nameCon(side, obj_name, "controller"))
    grp = cmds.rename(grpBase, ZR_nameCon(side, obj_name, "group"))

    # Store data 

    cmds.addAttr(ctrl, ln = "Object_Name", dataType = "string")
    cmds.setAttr(f"{ctrl}.Object_Name", obj_name, type = "string")
    cmds.addAttr(grp, ln = "Object_Name", dataType = "string")
    cmds.setAttr(f"{grp}.Object_Name", obj_name, type = "string")

    cmds.addAttr(ctrl, ln = "Object_Side", dataType = "string")
    cmds.setAttr(f"{ctrl}.Object_Side", side, type = "string")
    cmds.addAttr(grp, ln = "Object_Side", dataType = "string")
    cmds.setAttr(f"{grp}.Object_Side", side, type = "string")

    cmds.addAttr(ctrl, ln = "Object_type", dataType = "string")
    cmds.setAttr(f"{ctrl}.Object_type", "controller", type = "string")
    cmds.addAttr(grp, ln = "Object_type", dataType = "string")
    cmds.setAttr(f"{grp}.Object_type", "group", type = "string")
    
    cmds.addAttr(ctrl, ln = "Object_Size", attributeType = "float")
    cmds.setAttr(f"{ctrl}.Object_Size", size)

    
    # Return the name of the controller and offset group
    return(ctrl, grp)
    

#---------------------------------------------------------------
# Function : Creating a controler on selection
#---------------------------------------------------------------

def ZR_makeControlerSelection(shape,name, size) :

    # List selection
    sel = cmds.ls(sl=1)
    
    # Check : Is there a selection ?
    if len(sel) == 0 :
        cmds.error("!!! No object selected. Please select one object or more !!!")
        
    elif len(sel) > 1 :
        object_number = 0 
        for object in sel :
            ZR_make_controler(object,shape,f"{name}{str(object_number)}",size)
            object_number = object_number+1
            
        
    else :   
        # For each selected objects, create a controller
        for object in sel :
            ZR_make_controler(object,shape,name,size)
            

#---------------------------------------------------------------
# Function : Renaming selection
#---------------------------------------------------------------

def ZR_rename_selection(name):

    # List selection
    sel = cmds.ls(sl=1)
    
    # Check : Is there a selection ?
    if len(sel) == 0 :
        cmds.error("!!! No object selected. Please select one object or more !!!")

    else : 

        for each in sel :

            # Check object data

            obj_type = cmds.getAttr(f"{each}.Object_type")
            obj_side = cmds.getAttr(f"{each}.Object_Side")

            if obj_type == "group" :

                # Look for the parented controller

                child_ctrl = cmds.listRelatives(each, c = True)
                child_type = cmds.getAttr(f"{child_ctrl[0]}.Object_type")
                child_side = cmds.getAttr(f"{child_ctrl[0]}.Object_Side")

                # Rename 

                renamed_group = cmds.rename(each, ZR_nameCon(obj_side, name, obj_type))
                renamed_ctrl = cmds.rename(child_ctrl[0], ZR_nameCon(child_side, name, child_type))

            elif obj_type == "controller" :

                # Look for offset group

                parent_group = cmds.listRelatives(each, p = True)
                parent_type = cmds.getAttr(f"{parent_group[0]}.Object_type")
                parent_side = cmds.getAttr(f"{parent_group[0]}.Object_Side")

                # Rename 

                renamed_ctrl = cmds.rename(each, ZR_nameCon(obj_side, name, obj_type))
                renamed_group = cmds.rename(parent_group[0], ZR_nameCon(parent_side, name, parent_type))
                
            # Update data
            
            cmds.setAttr(f"{renamed_ctrl}.Object_Name", name, type = "string")
            cmds.setAttr(f"{renamed_group}.Object_Name", name, type = "string")

#---------------------------------------------------------------
# Function : Resizing a controler on selection
#---------------------------------------------------------------

def ZR_resize_ctl(size_value) :
    
    sel = cmds.ls(sl = True)
    
    for each in sel :
        original_size = cmds.getAttr(f"{each}.Object_Size")
        new_size = size_value/original_size
        cmds.setAttr(f"{each}.scaleX", new_size)
        cmds.setAttr(f"{each}.scaleY", new_size)
        cmds.setAttr(f"{each}.scaleZ", new_size)
        cmds.makeIdentity(each, a = True)
    
    # Update data
            
        cmds.setAttr(f"{each}.Object_Size", size_value)
    
#---------------------------------------------------------------
# Function : Change color on selection
#---------------------------------------------------------------

def ZR_change_selection_color(new_color) :

    # List selection
    sel = cmds.ls(sl=1)
    
    # Check : Is there a selection ?
    if len(sel) == 0 :
        cmds.error("!!! No object selected. Please select one object or more !!!")
        
    else :   
        # For each selected objects, find the shape and set attribute
        for object in sel :
            shape = cmds.listRelatives(object, c = True, s = True)
            cmds.setAttr(f"{shape[0]}.overrideEnabled", 1)
            cmds.setAttr(f"{shape[0]}.overrideColor", new_color)

#---------------------------------------------------------------
# Function : Set Always Draw on Top attribute on selection
#---------------------------------------------------------------

def ZR_draw_on_top_selection() :

    # List selection
    sel = cmds.ls(sl=1)
    
    # Check : Is there a selection ?
    if len(sel) == 0 :
        cmds.error("!!! No object selected. Please select one object or more !!!")
        
    else :   
        # For each selected objects, find the shape and set attribute
        for object in sel :
            shape = cmds.listRelatives(object, c = True, s = True)
            cmds.setAttr(f"{shape[0]}.alwaysDrawOnTop", 1)

#---------------------------------------------------------------
# Function : Change shape on selected controller
#---------------------------------------------------------------

def ZR_change_shape_selection(shape) :

    # List selection
    sel = cmds.ls(sl=1)
    
    # Check : Is there a selection ?
    if len(sel) < 1 :
        cmds.error("!!! No object selected. Please select one object or more !!!")
        
    else :
        for each in sel :
            
            # Create a new shape
            new_controller = chosen_shape(shape)
                    
            # Delete the old shape
            old_shape = cmds.listRelatives(each, c = True, s = True)
            old_color = cmds.getAttr(f"{old_shape[0]}.overrideColor")
            cmds.delete(old_shape)
            
            # Parent new shape to selected controller
            new_shape = cmds.listRelatives(new_controller, c = True, s = True)
            cmds.setAttr(f"{new_shape[0]}.overrideEnabled", 1)
            cmds.setAttr(f"{new_shape[0]}.overrideColor", old_color)
            cmds.parent(new_shape, each, r = True, s = True)
            cmds.delete(new_controller)

            
#---------------------------------------------------------------
# Function : Mirror the selected controller
#--------------------------------------------------------------

def ZR_mirror_selection():
    
    sel = cmds.ls(sl = True)

    for each in sel :
        name_split = each.split("_")
        side = name_split[0]
        name = name_split[1]
    
        if side == "L" :
            new_side = "R"
            new_colour = 13
        
        elif side == "R":
            new_side = "L"
            new_colour = 6

        old_group = cmds.listRelatives(each, p = True)

        parent_name = old_group[0].split("_")

        new_group = cmds.duplicate(old_group, n = ZR_nameCon(new_side, name, "group"), rc = True)
        new_child = cmds.listRelatives(new_group, c= True)
        new_controller = cmds.rename(new_child[0], ZR_nameCon(new_side, name, "controller"))

        obj_children = cmds.listRelatives(new_controller, ad = True)
        obj_shape = obj_children[0]

        cmds.setAttr(f"{obj_shape}.overrideColor", new_colour)

        orient_group = cmds.group(empty = True, n = ZR_nameCon(new_side, f"{name}Orient", "group"))
        cmds.parent(new_group[0], orient_group)
        cmds.setAttr(f"{orient_group}.scaleX", -1)