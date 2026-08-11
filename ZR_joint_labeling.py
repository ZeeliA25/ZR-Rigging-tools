#--------------------------------------------------------------#
#                     ZR Joint Labeling                        #
#                     Author : ZeeliA                          #
#                     v.2026-02-06-001                         #
#--------------------------------------------------------------#

import maya.cmds as cmds

#---------------------------------------------------------------
# Function : Label joints according to name
#---------------------------------------------------------------

def ZR_joint_labeling(obj) :

    name = obj.split("_")
    spacePosition = name[0]
    side = 0
    if spacePosition == "L":
        side = 1
    elif spacePosition == "R":
        side = 2
    else:
        side = 0 

    cmds.setAttr(f"{obj}.side", side)
    cmds.setAttr(f"{obj}.type", 18)
    cmds.setAttr(f"{obj}.otherType", name[1], type = "string")
        
#---------------------------------------------------------------
# Function : Label selected joints
#---------------------------------------------------------------

def ZR_selection_labeling() :
    sel = cmds.ls(sl = True) 

    for each in sel :
        ZR_joint_labeling(each)
