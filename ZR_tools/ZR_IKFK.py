#--------------------------------------------------------------#
#                       ZR IKFK                                #
#                     Author : ZeeliA                          #
#                v.2026-08-08-001 / Maya 2025                  #
#--------------------------------------------------------------#

# Import modules

from PySide6 import QtWidgets
from PySide6 import QtCore

from ZR_nameCon import *
from ZR_make_controler import *
from ZR_display_curve import *
from ZR_rotatePlane import *
from ZR_ribbon_maker import *
from ZR_reverse_foot import *
from ZR_mirror import *
from ZR_joint_labeling import *

def ZR_IKFK(side, limb_type, mirror_value, reverse_value, ribbon_value, ribbon_01_number, ribbon_02_number, temp_locators):
    
    #---------------------------------------------------------------
    # Identify different parts of the IKFK system
    #---------------------------------------------------------------
    
    # List selection  
    sel = cmds.ls(sl=True, type = "joint")
    
    # Check only one object is selected 
    if len(sel) != 1 :
        cmds.error("Too many arguments selected")
    
    dad = sel[0]
    
    # Look for selection's children (elbow and wrist)
    son = cmds.listRelatives(dad, c = True)
    grandson = cmds.listRelatives(son, c = True)
    cousin = cmds.listRelatives(grandson, c = True)
    cousinEnd = cmds.listRelatives(cousin, c = True)
    grandsonEnd = cmds.listRelatives(cousinEnd, c = True)
    
    # Look for selection's parent (clavicle)
    grandDad = cmds.listRelatives(dad, p = True)
        
    # Determine reverse side for eventual mirroring
    side = side
    
    if side == "left":
        reverse_side = "right"
        
    elif side == "right" :
        reverse_side = "left"
    
    # Determine if it's an arm or a leg  
    if limb_type == "arm" :
        grandDadName = "clavicle"
        dadName = "shoulder"
        sonName = "elbow"
        grandsonName = "wrist"
        limb = "hand"
    
    elif limb_type == "leg" :
        grandDadName = "hipOrient"
        dadName = "hip"
        sonName = "knee"
        grandsonName = "ankle"
        limb = "foot"
        digit = "toes"  
    
    
    # Rename skinning joints
    if limb_type == "arm" :
        grandDadSK = cmds.rename(grandDad, ZR_nameCon(side, grandDadName, "skin"))
    
    dadSK = cmds.rename(dad, ZR_nameCon(side, dadName, "skin"))
    ZR_joint_labeling(dadSK)
    sonSK = cmds.rename(son, ZR_nameCon(side, sonName, "skin"))
    ZR_joint_labeling(sonSK)
    grandsonSK = cmds.rename(grandson, ZR_nameCon(side, grandsonName, "skin"))
    ZR_joint_labeling(grandsonSK)
    
    if limb_type == "leg" :
        grandDadSK = cmds.rename(grandDad, ZR_nameCon(side, grandDadName, "joint"))
        cousinSK = cmds.rename(cousin, ZR_nameCon(side, digit, "skin"))
        ZR_joint_labeling(cousinSK)
        cousinEndSK = cmds.rename(cousinEnd, ZR_nameCon(side, digit, "skinEnd"))
        grandsonEndSK = cmds.rename(grandsonEnd, ZR_nameCon(side, grandsonName, "skinEnd"))
    
    # Get main controller's size
    globalSize = cmds.getAttr(f"C_main_ctl.GEO_SIZE")
    
    #---------------------------------------------------------------
    # Creation of global controller
    #---------------------------------------------------------------
    
    # Creation of Global locator
    globalLoc = cmds.spaceLocator(n = ZR_nameCon(side, limb_type, "locator"))
    
    # Create IKFK attribute / Match transform 
    IKFK = cmds.addAttr(globalLoc[0], k = True, ln="IKFK", defaultValue=1, minValue=0, maxValue=1, at = "float")
    cmds.matchTransform(globalLoc[0], dadSK)
    
    # Parent locator to "RIGGING" group if it exists
    if (cmds.objExists("RIGGING")) == 1 :
        cmds.parent(globalLoc[0], "RIGGING")
    
    # Constraint global locator by clavicle 
    cmds.parentConstraint(grandDadSK, globalLoc, mo = 1)
    
    #---------------------------------------------------------------
    # FK system
    #---------------------------------------------------------------
    
    # Creation of controllers for : shoulder / elbow / wrist
    dadCtlBase = ZR_make_controler(dadSK, circle_shape, dadName, 1)
    sonCtlBase = ZR_make_controler(sonSK, circle_shape, sonName, 1)
    grandsonCtlBase = ZR_make_controler(grandsonSK, circle_shape, grandsonName, 1)
    
    if limb_type == "leg" :
        cousinCtlBase = ZR_make_controler(cousinSK, half_circle_shape, digit, 1)
        cousinCtl = cousinCtlBase[0]
        cousinGrp = cousinCtlBase[1]
    
    
    # Find FK controllers
    dadCtl = dadCtlBase[0]
    sonCtl = sonCtlBase[0]
    grandsonCtl = grandsonCtlBase[0]
    
    # Find FK placement groups 
    dadGrp = dadCtlBase[1]
    sonGrp = sonCtlBase[1]
    grandsonGrp = grandsonCtlBase[1]
    
    # Creation of FK pole vector
    FKpvBase = ZR_make_controler(sonSK, sphere_shape, f"FK{limb_type}PV", 1)
    FKpvCtl = FKpvBase[0]
    FKpvGrp = FKpvBase[1]
    
    cmds.matchTransform(FKpvGrp, FKpvCtl)
    
    # Place FK pole vector
    ZR_rotatePlane(dadSK, sonSK, grandsonSK)
    cmds.matchTransform(FKpvGrp, "previz_loc")
    
    # FK hierarchy 
    cmds.parent(sonGrp, dadCtl)
    cmds.parent(grandsonGrp, sonCtl)
    cmds.parent(FKpvGrp, sonCtl)
    
    if limb_type == "leg" :
        cmds.parent(cousinGrp, grandsonCtl)
    
    # Hide FK pole vector 
    cmds.setAttr(f"{FKpvGrp}.visibility", 0)
    
    # Constraint shoulder group with clavicle
    cmds.parentConstraint(grandDadSK, dadGrp, mo=1)
    
    # Shoulder Follow World attribute
    if (cmds.objExists("worldFollow_loc")) :
        worldLoc = "worldFollow_loc"
    else :
        worldLoc = cmds.spaceLocator(n=ZR_nameCon("","worldFollow","locator"))
        cmds.parent(worldLoc, "RIGGING")
        
    if (cmds.objExists("chestFollow_loc")) :
        chestLoc = "chestFollow_loc"
    else :
        chestLoc = cmds.spaceLocator(n=ZR_nameCon("","chestFollow","locator"))
        chest = cmds.listRelatives(grandDadSK, p = True)
        cmds.matchTransform(chestLoc, chest[0], pos=True, rot=False)
        cmds.parentConstraint(chest[0], chestLoc, mo = 1)
        cmds.parent(chestLoc, "RIGGING")
        
    if limb_type == "arm" :
        cmds.addAttr(dadCtl, k=1, ln="Follow_World", defaultValue=1, minValue=0, maxValue=1)
        # Orient constraint between world and chest
    
        if (cmds.objExists("worldFollow_loc")) :
            worldLoc = "worldFollow_loc"
        else :
            worldLoc = cmds.spaceLocator(n=ZR_nameCon("","worldFollow","locator"))
            cmds.parent(worldLoc, "RIGGING")
            
        if (cmds.objExists("chestFollow_loc")) :
            chestLoc = "chestFollow_loc"
        else :
            chestLoc = cmds.spaceLocator(n=ZR_nameCon("","chestFollow","locator"))
            chest = cmds.listRelatives(grandDadSK, p = True)
            cmds.matchTransform(chestLoc, chest[0], pos=True, rot=False)
            cmds.parentConstraint(chest[0], chestLoc, mo = 1)
            cmds.parent(chestLoc, "RIGGING")
    
            offsetOrientFK = cmds.group(em = 1, name = ZR_nameCon(side, f"{limb_type}offsetOrient", "group"))
            cmds.matchTransform(offsetOrientFK, dadCtl)
            cmds.parent(offsetOrientFK, dadGrp)
            cmds.parent(dadCtl, offsetOrientFK)
            followConstraint = cmds.orientConstraint(worldLoc, chestLoc, offsetOrientFK, mo=1) #only when limb is an arm
            reverseNode = cmds.createNode("reverse")
            cmds.connectAttr(f"{dadCtl}.Follow_World", f"{reverseNode}.inputX")
            cmds.connectAttr(f"{reverseNode}.outputX", f"{followConstraint[0]}.chestFollow_locW1.")
            cmds.connectAttr(f"{dadCtl}.Follow_World", f"{followConstraint[0]}.worldFollow_locW0.") 
    
    
    # Proxy atribute IKFK on FK controllers
    cmds.addAttr(dadCtl, ln="IKFK", pxy= f"{globalLoc[0]}.IKFK")
    cmds.addAttr(sonCtl, ln="IKFK", pxy= f"{globalLoc[0]}.IKFK")
    cmds.addAttr(grandsonCtl, ln="IKFK", pxy= f"{globalLoc[0]}.IKFK")
    
    if limb_type == "leg" :
        cmds.addAttr(cousinCtl, ln="IKFK", pxy = f"{globalLoc[0]}.IKFK")
    
    #----------------------------------------------------------------
    # IK System
    #----------------------------------------------------------------
     
    # Create IK chain by duplicating the FK joints and deleting the extra joints 
    IKchain = cmds.duplicate(dadSK, rc= 1 )
    
    counter = 0
    
    if limb_type == "arm" :
        for IKjoint in IKchain :
            if counter < 3 :
                counter = counter+1
            else :
                if cmds.objExists(IKjoint) == 1 :
                    cmds.delete(IKjoint)
    
    if limb_type == "leg" :
        for IKjoint in IKchain :
            if counter < 5 :
                counter = counter+1
            else :
                if cmds.objExists(IKjoint) == 1 :
                    cmds.delete(IKjoint)
    
    # Rename IK joints
    dadIK = cmds.rename(IKchain[0], ZR_nameCon(side, dadName, "rig"))
    sonIK = cmds.rename(IKchain[1], ZR_nameCon(side, sonName, "rig"))
    grandsonIK = cmds.rename(IKchain[2], ZR_nameCon(side, grandsonName, "rig"))
    
    if limb_type == "leg" :
        cousinIK = cmds.rename(IKchain[3], ZR_nameCon(side, digit, "rig"))
        cousinEndIK = cmds.rename(IKchain[4], ZR_nameCon(side, digit, "rigEnd"))
        
    # Parent IK chain to au global locator
    cmds.parent(dadIK, globalLoc[0])
    
    # Create hand IK controller  
    if mirror_value == 1 :
        hand_mirror = ZR_mirror(ZR_nameCon(reverse_side, limb, "controller"))
        handIKctl = hand_mirror[0]
        handIKgrp = hand_mirror[1]
        
    else :
        
        handIKbase = ZR_make_controler(grandsonIK, cube_shape, limb, 1)
        handIKctl = handIKbase[0]
        handIKgrp = handIKbase[1]
    
    # Create pole vector
    pvBase = ZR_make_controler(sonIK, sphere_shape, f"IK{limb_type}PV", 1)
    pvCtl = pvBase[0]
    pvGrp = pvBase[1]
    
    cmds.matchTransform(pvGrp, pvCtl)
    
    # Place pole Vector
    cmds.matchTransform(pvGrp, "previz_loc")
    cmds.delete("PREVIZ")
    
    
    # Constrain pole Vector
    mainCtl = "C_main_ctl"
    cmds.addAttr(pvCtl, longName = "Follow_Main", attributeType = "float", k=1, min = 0, max=1, defaultValue=1)
    pvParentConstraint = cmds.parentConstraint(mainCtl, handIKctl, pvGrp, mo=1)
    cmds.setAttr(f"{pvParentConstraint[0]}.interpType", 2)
    
    reverseNode = cmds.createNode("reverse")
    
    cmds.connectAttr(f"{pvCtl}.Follow_Main", f"{pvParentConstraint[0]}.{mainCtl}W0")
    cmds.connectAttr(f"{pvCtl}.Follow_Main", f"{reverseNode}.inputX")
    cmds.connectAttr(f"{reverseNode}.outputX", f"{pvParentConstraint[0]}.{handIKctl}W1")
    
    if ribbon_value == 0 :
        # Create display curve
        curveIKPv = ZR_display_curve(pvCtl, sonIK)
        curveIKPv = cmds.rename(ZR_nameCon(side, f"{limb_type}PV", "curve"))
        cmds.connectAttr(f"{globalLoc[0]}.IKFK", f"{curveIKPv}.visibility")
    
    # Add the attribute "Follow World" to the IK hand controller
    cmds.addAttr(handIKctl, ln = "Follow_World", k=1, defaultValue=1, minValue=0, maxValue=1)
    
    # Blend constraint between the world and IK hand
    offsetOrientIK = cmds.group(em = 1, name = ZR_nameCon(side, f"{limb_type}offsetOrientIK", "group"))
    
    if mirror_value == 1 :
        cmds.matchTransform(offsetOrientIK, ZR_nameCon(reverse_side, limb, "controller"))
        mirror_grp = cmds.group(em = True, n = ZR_nameCon(reverse_side, f"{limb_type}offsetOrientIKMirror", "group"))
        cmds.parent(offsetOrientIK, mirror_grp)
        cmds.setAttr(f"{mirror_grp}.scaleX", -1)
        cmds.parent(offsetOrientIK, handIKgrp)
        cmds.delete(mirror_grp)
    else :
        cmds.matchTransform(offsetOrientIK, handIKgrp)
        cmds.parent(offsetOrientIK, handIKgrp)
        
    cmds.parent(handIKctl, offsetOrientIK)
    followIK = cmds.orientConstraint(worldLoc, offsetOrientIK, mo=1)
    cmds.connectAttr(f"{handIKctl}.Follow_World", f"{followIK[0]}.worldFollow_locW0.")
     
    # Create IK handle, parent it to the controller and hide it
    ikRpHandle = cmds.ikHandle(n=ZR_nameCon(side, f"{limb_type}IKRP", 'handle') , startJoint=dadIK , endEffector=grandsonIK, solver="ikRPsolver")
    cmds.parent(ikRpHandle[0], handIKctl)
    
    cmds.setAttr(f"{ikRpHandle[0]}.visibility", 0, lock=1)
    cmds.setAttr(f"{ikRpHandle[0]}.translate", lock=1)
    cmds.setAttr(f"{ikRpHandle[0]}.rotate", lock=1)
    cmds.setAttr(f"{ikRpHandle[0]}.scale", lock=1)
    
    # Constrain IK handle to the pole vector
    cmds.poleVectorConstraint(pvCtl, ikRpHandle[0])
     
    # Orient constraint hand joint by IK hand controller
    cmds.orientConstraint(handIKctl, grandsonIK)
    
    # Proxy of IKFK attribute from "GLOBAL" locator to the IK controllers  
    cmds.addAttr(handIKctl, ln="IKFK", pxy= f"{globalLoc[0]}.IKFK")
    cmds.addAttr(pvCtl, ln="IKFK", pxy= f"{globalLoc[0]}.IKFK")
     
    #----------------------------------------------------------------
    # Reverse foot
    #----------------------------------------------------------------

    # Create IK handle (single chain) for the foot   
    print("reverse foot is here :",side, handIKctl)
    
    if reverse_value == 1 :
        footIKSCHandle = cmds.ikHandle(n = ZR_nameCon(side, "footIKSC", "handle"), startJoint = grandsonIK, endEffector = cousinIK, solver = "ikSCsolver")
        toesIKSCHandle = cmds.ikHandle(n = ZR_nameCon(side, "toesIKSC", "handle"), startJoint = cousinIK, endEffector = cousinEndIK, solver = "ikSCsolver")
    
        reverse_foot = ZR_reverse_foot(side, handIKctl, temp_locators)
    
        cmds.parent(toesIKSCHandle[0], reverse_foot[0])
        cmds.parent(footIKSCHandle[0], reverse_foot[1])
        cmds.parent(ikRpHandle[0], reverse_foot[2])
    
        cmds.setAttr(f"{reverse_foot[3]}.visibility", 0)
    
    #----------------------------------------------------------------
    # Stretch :)
    #----------------------------------------------------------------
    
    cmds.addAttr(handIKctl, ln = "Stretch_Max", k = 1, min = 1, max = 10)
    
    distance = cmds.createNode("distanceBetween")
    cmds.connectAttr(f"{globalLoc[0]}.worldMatrix[0]", f"{distance}.inMatrix1")
    cmds.connectAttr(f"{handIKctl}.worldMatrix", f"{distance}.inMatrix2")
    
    mainScale = cmds.createNode("floatMath")
    cmds.setAttr(f"{mainScale}.operation", 2)
    
    cmds.connectAttr(f"{mainCtl}.scaleX", f"{mainScale}.floatA")
    
    lengthA = cmds.getAttr(f"{sonIK}.translateX")
    lengthB = cmds.getAttr(f"{grandsonIK}.translateX")
    armLength = (lengthA + lengthB)
    if  armLength < 0 :
        armLength = (lengthA + lengthB)*(-1)
    
    cmds.setAttr(f"{mainScale}.floatB", armLength)
    coefStretch = cmds.createNode("multiplyDivide")
    cmds.setAttr(f"{coefStretch}.operation", 2)
    cmds.connectAttr(f"{distance}.distance", f"{coefStretch}.input1X")
    cmds.connectAttr(f"{mainScale}.outFloat", f"{coefStretch}.input2X")
    
    clamp = cmds.createNode("clamp")
    cmds.setAttr(f"{clamp}.minR", 1)
    cmds.connectAttr(f"{coefStretch}.outputX", f"{clamp}.inputR")
    cmds.connectAttr(f"{handIKctl}.Stretch_Max", f"{clamp}.maxR")
    
    multiplySon = cmds.createNode("floatMath")
    cmds.setAttr(f"{multiplySon}.operation", 2)
    cmds.setAttr(f"{multiplySon}.floatB", lengthA)
    cmds.connectAttr(f"{clamp}.outputR", f"{multiplySon}.floatA")
    cmds.connectAttr(f"{multiplySon}.outFloat", f"{sonIK}.translateX")
    
    multiplyGrandson = cmds.createNode("floatMath")
    cmds.setAttr(f"{multiplyGrandson}.operation", 2)
    cmds.setAttr(f"{multiplyGrandson}.floatB", lengthB)
    cmds.connectAttr(f"{clamp}.outputR", f"{multiplyGrandson}.floatA")
    cmds.connectAttr(f"{multiplyGrandson}.outFloat", f"{grandsonIK}.translateX")
    
    #---------------------------------------------------------------
    # Blend system
    #---------------------------------------------------------------
    
    # Parent constraint joints to the controllers
    blendDad = cmds.parentConstraint(dadCtl, dadIK, dadSK)
    cmds.setAttr(f"{blendDad[0]}.interpType", 2)
    
    blendSon = cmds.parentConstraint(sonCtl, sonIK, sonSK)
    cmds.setAttr(f"{blendSon[0]}.interpType", 2)
    
    blendGrandson = cmds.parentConstraint(grandsonCtl, grandsonIK, grandsonSK)
    cmds.setAttr(f"{blendGrandson[0]}.interpType", 2)
    
    if limb_type == "leg" :
        blendCousin = cmds.parentConstraint(cousinCtl, cousinIK, cousinSK)
        cmds.setAttr(f"{blendCousin[0]}.interpType", 2)
    
    
    
    reverseNode = cmds.createNode("reverse")
    cmds.connectAttr(f"{globalLoc[0]}.IKFK", f"{reverseNode}.inputX")
    cmds.connectAttr(f"{reverseNode}.outputX", f"{blendDad[0]}.{ dadCtl}W0")
    cmds.connectAttr(f"{globalLoc[0]}.IKFK", f"{blendDad[0]}.{dadIK}W1")
    
    cmds.connectAttr(f"{reverseNode}.outputX",f"{ blendSon[0]}.{sonCtl}W0")
    cmds.connectAttr(f"{globalLoc[0]}.IKFK", f"{blendSon[0]}.{sonIK}W1")
    
    cmds.connectAttr(f"{reverseNode}.outputX", f"{blendGrandson[0]}.{grandsonCtl}W0")
    cmds.connectAttr(f"{globalLoc[0]}.IKFK", f"{blendGrandson[0]}.{grandsonIK}W1")
    
    if limb_type == "leg" :
        cmds.connectAttr(f"{reverseNode}.outputX", f"{blendCousin[0]}.{cousinCtl}W0")
        cmds.connectAttr(f"{globalLoc[0]}.IKFK", f"{blendCousin[0]}.{cousinIK}W1")
    
    
    cmds.connectAttr(f"{globalLoc[0]}.IKFK", f"{handIKgrp}.visibility")
    cmds.connectAttr(f"{globalLoc[0]}.IKFK", f"{pvGrp}.visibility")
    
    cmds.connectAttr(f"{reverseNode}.outputX", f"{dadGrp}.visibility")
    
    ctrlList = cmds.ls(dadCtl, sonCtl, grandsonCtl, FKpvCtl, handIKctl, pvCtl, dadIK, sonIK, grandsonIK)
    
    for ctrl in ctrlList :
        cmds.addAttr(ctrl, ln = "GLOBAL", dataType = "string")
        cmds.setAttr(f"{ctrl}.GLOBAL", globalLoc[0], type = "string", lock = 1)
    
    #---------------------------------------------------------------
    # Ribbon system
    #---------------------------------------------------------------
    
    if ribbon_value == 1 :
        
        # Duplicate son joint
        sonRib = cmds.duplicate(sonSK, rc = 1, ic = 0)
        
        cmds.delete(sonRib[1])
        
        sonSK = cmds.rename(sonSK, ZR_nameCon(side, sonName, "joint"))
        sonRib = cmds.rename(sonRib[0], ZR_nameCon(side, sonName, "skin"))
        
        # Create the ribbon 
        dadCurves = ZR_ribbon_maker(dadSK, sonRib, "Start", globalLoc[0], ribbon_01_number)
        sonCurves = ZR_ribbon_maker(sonRib, grandsonSK, "End", globalLoc[0], ribbon_02_number)
        
        # Create the ribbon controllers
        if mirror_value == 1 :
            dadRibCtlbase = ZR_mirror(ZR_nameCon(reverse_side, f"upper{limb_type}Ribbon", "controller"))
            sonRibCtlBase = ZR_mirror(ZR_nameCon(reverse_side, f"lower{limb_type}Ribbon", "controller"))
            midRibCtlBase = ZR_mirror(ZR_nameCon(reverse_side, f"{sonName}Ribbon", "controller"))
        
        else :
            dadRibCtlbase = ZR_make_controler(dadCurves[1], square_shape, ZR_nameCon(side, f"upper{limb_type}Ribbon", "controller"), 1)
            sonRibCtlBase = ZR_make_controler(sonCurves[1], square_shape, ZR_nameCon(side, f"lower{limb_type}Ribbon", "controller"), 1)
            midRibCtlBase = ZR_make_controler(dadCurves[2], sphere_shape, ZR_nameCon(side, f"{sonName}Ribbon", "controller"), 1)
        
        dadRibCtl = cmds.rename(dadRibCtlbase[0], ZR_nameCon(side, f"upper{limb_type}Ribbon", "controller")) 
        dadRibGrp = cmds.rename(dadRibCtlbase[1], ZR_nameCon(side, f"upper{limb_type}Ribbon", "group")) 
        
        sonRibCtl = cmds.rename(sonRibCtlBase[0], ZR_nameCon(side, f"lower{limb_type}Ribbon", "controller")) 
        sonRibGrp = cmds.rename(sonRibCtlBase[1], ZR_nameCon(side, f"lower{limb_type}Ribbon", "group")) 
        
        midRibCtl = cmds.rename(midRibCtlBase[0], ZR_nameCon(side, f"{sonName}Ribbon", "controller")) 
        midRibGrp = cmds.rename(midRibCtlBase[1], ZR_nameCon(side, f"{sonName}Ribbon", "group"))        
        
        # List connections
        blendMatrixDad = cmds.listConnections((f"{dadCurves[1]}.offsetParentMatrix"), source = 1, type = "blendMatrix")
        blendMatrixSon = cmds.listConnections((f"{sonCurves[1]}.offsetParentMatrix"), source = 1, type = "blendMatrix")
        
        # Connect blend matrix nodes to groups 
        parentGrp = cmds.listRelatives(dadRibGrp, parent = 1)
        
        multMatrixRibDad = cmds.createNode("multMatrix")
        multMatrixRibSon = cmds.createNode("multMatrix")
        
        cmds.connectAttr((f"{blendMatrixDad[0]}.outputMatrix"), (f"{multMatrixRibDad}.matrixIn[0]"))
        cmds.connectAttr((f"{blendMatrixSon[0]}.outputMatrix"), (f"{multMatrixRibSon}.matrixIn[0]"))
        
        cmds.connectAttr(f"{parentGrp[0]}.worldInverseMatrix[0]", f"{multMatrixRibDad}.matrixIn[1]")
        cmds.connectAttr(f"{parentGrp[0]}.worldInverseMatrix[0]", f"{multMatrixRibSon}.matrixIn[1]")
        
        cmds.connectAttr(f"{multMatrixRibDad}.matrixSum", f"{dadRibGrp}.offsetParentMatrix")
        cmds.connectAttr(f"{multMatrixRibSon}.matrixSum", f"{sonRibGrp}.offsetParentMatrix")
        
        cmds.setAttr(f"{dadRibGrp}.translate", 0,0,0)
        cmds.setAttr(f"{dadRibGrp}.rotate", 0,0,0)
        
        cmds.setAttr(f"{sonRibGrp}.translate", 0,0,0)
        cmds.setAttr(f"{sonRibGrp}.rotate", 0,0,0)
        
        # Connect controllers to curves 
        cmds.connectAttr(f"{dadRibCtl}.translate", f"{dadCurves[1]}.translate")
        cmds.connectAttr(f"{dadRibCtl}.rotate", f"{dadCurves[1]}.rotate")
        cmds.connectAttr(f"{sonRibCtl}.translate", f"{sonCurves[1]}.translate")
        cmds.connectAttr(f"{sonRibCtl}.rotate", f"{sonCurves[1]}.rotate")
        
        # Constraint sonRib with midRibCtl 
        midRib_offset_grp = cmds.group(em = True, n = ZR_nameCon(side, f"{sonName}RibbonOffset", "group"))
        cmds.parent(midRib_offset_grp, midRibGrp)
        cmds.setAttr(f"{midRib_offset_grp}.translate", 0,0,0)
        cmds.setAttr(f"{midRib_offset_grp}.rotate", 0,0,0)
        cmds.setAttr(f"{midRib_offset_grp}.scale", 1,1,1)
        cmds.parent(midRibCtl, midRib_offset_grp)
        cmds.orientConstraint(midRibCtl, sonRib)
        cmds.pointConstraint(midRibCtl, sonRib)
        
        # Constraint and connect midRib offset
        midRib_multMatrix = cmds.createNode("multMatrix")
        rib_compose_matrix = cmds.createNode("composeMatrix")
        
        son_orientX = cmds.getAttr(f"{sonSK}.jointOrientX")
        son_orientY = cmds.getAttr(f"{sonSK}.jointOrientY")
        son_orientZ = cmds.getAttr(f"{sonSK}.jointOrientZ")

        cmds.setAttr(f"{rib_compose_matrix}.inputRotateX", son_orientX)
        cmds.setAttr(f"{rib_compose_matrix}.inputRotateY", son_orientY)
        cmds.setAttr(f"{rib_compose_matrix}.inputRotateZ", son_orientZ)
            
        cmds.connectAttr(f"{rib_compose_matrix}.outputMatrix", f"{midRib_multMatrix}.matrixIn[0]")
        cmds.connectAttr(f"{dadSK}.worldMatrix[0]", f"{midRib_multMatrix}.matrixIn[1]")
        cmds.connectAttr(f"{midRibGrp}.worldInverseMatrix[0]", f"{midRib_multMatrix}.matrixIn[2]")
        
        cmds.connectAttr(f"{midRib_multMatrix}.matrixSum", f"{midRib_offset_grp}.offsetParentMatrix") 

        midRib_point_constraint = cmds.pointConstraint(pvCtl, sonSK, midRib_offset_grp)
        cmds.setAttr(f"{midRib_point_constraint[0]}.{pvCtl}W0", 0)
        mult_mid_node = cmds.createNode("multiplyDivide")
        
        cmds.setAttr(f"{mult_mid_node}.input2X", 0.5)
        cmds.setAttr(f"{mult_mid_node}.input2Y", 0.5)
        cmds.setAttr(f"{mult_mid_node}.input2Z", 0.5)
        
        cmds.connectAttr(f"{sonSK}.rotate", f"{mult_mid_node}.input1")
        cmds.connectAttr(f"{mult_mid_node}.output", f"{midRib_offset_grp}.rotate")        
        
        # Add sticky attribute
        cmds.addAttr(pvCtl, k = True, ln = "STICKY", defaultValue=0, minValue=0, maxValue=1, at = "float")
        cmds.addAttr(midRibCtl, ln = "STICKY", pxy= f"{pvCtl}.STICKY")
        
        reverse_midRib = cmds.createNode("reverse")
        
        cmds.connectAttr(f"{pvCtl}.STICKY", f"{midRib_point_constraint[0]}.{pvCtl}W0")
        cmds.connectAttr(f"{pvCtl}.STICKY", f"{reverse_midRib}.inputX")
        cmds.connectAttr(f"{reverse_midRib}.outputX", f"{midRib_point_constraint[0]}.{sonSK}W1")
        
        # Create display curve
        curveIKPv = ZR_display_curve(pvCtl, sonRib)
        curveIKPv = cmds.rename(ZR_nameCon(side, f"{limb_type}PV", "curve"))
        cmds.connectAttr(f"{globalLoc[0]}.IKFK", f"{curveIKPv}.visibility")
        
      
    #---------------------------------------------------------------
    #META DATA IKFK
    #---------------------------------------------------------------
        
    cmds.addAttr(globalLoc[0], ln = "Limb_Type", dataType = "string")
    cmds.setAttr(f"{globalLoc[0]}.Limb_Type", limb_type, type = "string", lock=1)
    
    cmds.addAttr(globalLoc[0], ln = "FK_ctl_01", dataType = "string")
    cmds.setAttr(f"{globalLoc[0]}.FK_ctl_01", dadCtl, type = "string", lock=1)
    
    cmds.addAttr(globalLoc[0], ln = "FK_ctl_02", dataType = "string")
    cmds.setAttr(f"{globalLoc[0]}.FK_ctl_02", sonCtl, type = "string", lock=1)
    
    cmds.addAttr(globalLoc[0], ln = "FK_ctl_03", dataType = "string")
    cmds.setAttr(f"{globalLoc[0]}.FK_ctl_03", grandsonCtl, type = "string", lock=1)
    
    cmds.addAttr(globalLoc[0], ln = "FK_poleVector", dataType = "string")
    cmds.setAttr(f"{globalLoc[0]}.FK_poleVector", FKpvCtl, type = "string", lock=1)
    
    cmds.addAttr(globalLoc[0], ln = "IK_ctl_01", dataType = "string")
    cmds.setAttr(f"{globalLoc[0]}.IK_ctl_01", handIKctl, type = "string", lock=1)
    
    cmds.addAttr(globalLoc[0], ln = "IK_poleVector", dataType = "string")
    cmds.setAttr(f"{globalLoc[0]}.IK_poleVector", pvCtl, type = "string", lock=1)
    
    cmds.addAttr(globalLoc[0], ln = "IK_jnt_01", dataType = "string")
    cmds.setAttr(f"{globalLoc[0]}.IK_jnt_01", dadIK, type = "string", lock=1)
    
    cmds.addAttr(globalLoc[0], ln = "IK_jnt_02", dataType = "string")
    cmds.setAttr(f"{globalLoc[0]}.IK_jnt_02", sonIK, type = "string", lock=1)
    
    cmds.addAttr(globalLoc[0], ln = "IK_jnt_03", dataType = "string")
    cmds.setAttr(f"{globalLoc[0]}.IK_jnt_03", grandsonIK, type = "string", lock=1)
    