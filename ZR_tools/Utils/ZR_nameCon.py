#----------------------------------------------------------------#
#						ZR Name Convention						 #
#                     	Author : ZeeliA                          #
#						v.2026-04-02.003						 #
#----------------------------------------------------------------#

# Import commands
import maya.cmds as cmds

# ----------------------------------------------------------------
# Function : Naming convention
# ----------------------------------------------------------------


def ZR_nameCon(objSpace, objName, objType):

	objTypeName = ""

	if objType == "controller" :
		objTypeName = "ctl"

	elif objType == "locator" :
		objTypeName = "loc"

	elif objType == "skin" :
		objTypeName = "sk"

	elif objType == "skinEnd" :
		objTypeName = "se"

	elif objType == "rig":
		objTypeName = "ik"

	elif objType == "rigEnd":
		objTypeName = "ie"

	elif objType == "joint" :
		objTypeName = "jnt"
	
	elif objType == "group" :
		objTypeName = "grp"

	elif objType == "curve" :
		objTypeName = "crv"

	elif objType == "mesh" :
		objTypeName = "msh"

	elif objType == "cluster" :
		objTypeName = "clst"

	elif objType == "handle" :
		objTypeName = "hdl"

	objSpaceName = ""

	if objSpace == "" :
		objSpaceName = ""
		return (f"{objName}_{objTypeName}")

	else :

		if objSpace == "left" :
			objSpaceName = "L"

		elif objSpace == "L" :
			objSpaceName = "L"
			
		elif objSpace == "Left":
		    objSpaceName = "L"

		elif objSpace == "right" :
			objSpaceName = "R"
			
		elif objSpace == "Right" :
		    objSpaceName = "R"

		elif objSpace == "R" :
			objSpaceName = "R"

		elif objSpace == "center" :
			objSpaceName = "C"
			
		elif objSpace == "Center" :
		    objSpaceName = "C"
		
		elif objSpace == "C" :
			objSpaceName = "C"

		elif objSpace == "top" :
			objSpaceName = "Tip"

		elif objSpace == "bottom" :
			objSpaceName = "Root"

		elif objSpace == "middle" :
			objSpaceName = "Mid"

		return (f"{objSpaceName}_{objName}_{objTypeName}")
		
	