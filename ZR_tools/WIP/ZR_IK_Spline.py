#--------------------------------------------------------------#
#                     ZR IK Spline                             #
#                     Author : ZeeliA                          #
#                     v.2026-18-08-001                         #
#--------------------------------------------------------------#

import maya.cmds as cmds

from ZR_nameCon import*
from ZR_joint_labeling import*
from ZR_make_controler import*

# Determine the side and name of the object for the curve

side = "center"
name = "worm"
joints_number = 12
control_joints = 3
forward_axis = 5
up_axis = 0

# After placing the locators, use them as starting and ending points for the curve 

start_loc = ZR_nameCon(side, f"{name}Start", "locator")
end_loc = ZR_nameCon(side, f"{name}End", "locator")

curve_base = cmds.curve(d=1, p=[(0, 0, 0), (2, 0, 0)] )

# Rebuild curve 

curve_shape = cmds.listRelatives(curve_base, shapes=1)


cmds.connectAttr(f"{start_loc}.center", f"{curve_shape[0]}.controlPoints[0]")
cmds.connectAttr(f"{end_loc}.center", f"{curve_shape[0]}.controlPoints[1]")

cmds.disconnectAttr(f"{start_loc}.center", f"{curve_shape[0]}.controlPoints[0]")
cmds.disconnectAttr(f"{end_loc}.center", f"{curve_shape[0]}.controlPoints[1]")

curve_base = cmds.rebuildCurve(curve_base, ch = 1, s = joints_number+1, d = 3, kr = 0, rpo = 1)
spline_curve = cmds.rename(curve_base, ZR_nameCon(side, name, "curve"))
curve_shape = cmds.listRelatives(spline_curve, shapes=1)

# Store curve length

curve_info = cmds.createNode("curveInfo")
cmds.connectAttr(f"{curve_shape[0]}.worldSpace", f"{curve_info}.inputCurve")

cmds.addAttr(spline_curve, longName = "Curve_Length", attributeType = "float", k=1 )

cmds.connectAttr(f"{curve_info}.arcLength", f"{spline_curve}.Curve_Length")
curve_length = cmds.getAttr(f"{spline_curve}.Curve_Length")
cmds.disconnectAttr(f"{curve_info}.arcLength", f"{spline_curve}.Curve_Length")

cmds.delete(curve_info)


# Place joints 

start_spline_joint = cmds.createNode("joint", n = ZR_nameCon(side, f"{name}Spline0", "joint"))
end_spline_joint = cmds.createNode("joint", n = ZR_nameCon(side, f"{name}Spline{str(joints_number+1)}", "joint"))
cmds.matchTransform(start_spline_joint, start_loc)
cmds.matchTransform(end_spline_joint, end_loc)
ZR_joint_labeling(start_spline_joint)
ZR_joint_labeling(end_spline_joint)


for number in range(1, joints_number+1) :

        spline_joint = cmds.createNode("joint", n = ZR_nameCon(side, f"{name}Spline{str(number)}", "joint"))
        pointOnCurve_node = cmds.createNode("pointOnCurveInfo")
        cmds.connectAttr(f"{curve_shape[0]}.worldSpace", f"{pointOnCurve_node}.inputCurve")
        cmds.connectAttr(f"{pointOnCurve_node}.position", f"{spline_joint}.translate")
        cmds.setAttr(f"{pointOnCurve_node}.parameter", (number*(1/(joints_number+1))))
        cmds.disconnectAttr(f"{pointOnCurve_node}.position", f"{spline_joint}.translate")
        cmds.delete(pointOnCurve_node)
        cmds.parent(spline_joint, ZR_nameCon(side, f"{name}Spline{str(number-1)}", "joint"))
        ZR_joint_labeling(spline_joint)
        
cmds.parent(end_spline_joint,  ZR_nameCon(side, f"{name}Spline{str(joints_number)}", "joint"))

# Create ikSpline 

ikSpline_hdl = cmds.ikHandle(sol = "ikSplineSolver", sj = start_spline_joint, ee = end_spline_joint, c = spline_curve, ccv = 0, n = ZR_nameCon(side, f"{name}IKSp", "handle"))

curve_skin = []

# Advanced twist controls

cmds.setAttr(f"{ikSpline_hdl[0]}.dTwistControlEnable", 1)
cmds.setAttr(f"{ikSpline_hdl[0]}.dWorldUpType", 7)
cmds.setAttr(f"{ikSpline_hdl[0]}.dForwardAxis", forward_axis)
cmds.setAttr(f"{ikSpline_hdl[0]}.dWorldUpAxis", up_axis)
cmds.setAttr(f"{ikSpline_hdl[0]}.dTwistValueType", 2)
cmds.setAttr(f"{ikSpline_hdl[0]}.dTwistRampMult", -10)

ramp_node = cmds.createNode("ramp")
cmds.setAttr(f"{ramp_node}.interpolation", 4)

cmds.connectAttr(f"{ramp_node}.outColor", f"{ikSpline_hdl[0]}.dTwistRamp")

# Create control joints

for each in range(0, control_joints) :
    
    control_joint = cmds.createNode("joint", n = ZR_nameCon(side, f"{name}Curve{str(each)}", "joint"))
    control_placement = cmds.createNode("pointOnCurveInfo")
    cmds.connectAttr(f"{curve_shape[0]}.worldSpace", f"{control_placement}.inputCurve")
    cmds.connectAttr(f"{control_placement}.position", f"{control_joint}.translate")
    cmds.setAttr(f"{control_placement}.parameter", (each*(1/(control_joints-1))))
    cmds.disconnectAttr(f"{pointOnCurve_node}.position", f"{control_joint}.translate")
    cmds.delete(pointOnCurve_node)
    ZR_joint_labeling(control_joint)
    curve_skin.append(control_joint)
    if cmds.objExists("RIGGING"):
        cmds.parent(control_joint, "RIGGING")
    
# Create controllers

controllers_list = []

for each in range(0, control_joints) :
    
    control_joint = ZR_nameCon(side, f"{name}Curve{str(each)}", "joint")
    controller_base = ZR_make_controler(control_joint, cube_shape, ZR_nameCon(side, f"{name}Curve{str(each)}", "controller"))
    curve_ctl = controller_base[0]
    curve_grp = controller_base[1]
    curve_ctl = cmds.rename(curve_ctl, ZR_nameCon(side, f"{name}Curve{str(each)}", "controller"))
    curve_grp = cmds.rename(curve_grp, ZR_nameCon(side, f"{name}Curve{str(each)}", "group"))
    cmds.parentConstraint(curve_ctl, control_joint)
    cmds.connectAttr(f"{curve_ctl}.rotate", f"{ramp_node}.colorEntryList[{each}].color")
    cmds.setAttr(f"{ramp_node}.colorEntryList[{each}].position", each*(1/(control_joints-1)))
    controllers_list.append(curve_grp)
    
# Skin joints in list to the curve

cmds.skinCluster(curve_skin, spline_curve, tsb = True)

# Hierarchy

if cmds.objExists("RIGGING"):
    cmds.parent(ikSpline_hdl[0], "RIGGING")
    cmds.parent(start_spline_joint, "RIGGING")
    
if cmds.objExists("CURVES") :
    cmds.parent(spline_curve, "CURVES")
      
