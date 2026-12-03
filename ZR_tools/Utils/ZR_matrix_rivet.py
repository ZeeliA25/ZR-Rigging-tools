import maya.cmds as cmds

def ZR_matrix_rivet(inputSurface, uValue) :
	 #check if selected object is a nurbSurface


	#Creation and parameters of pointOnSurfaceInfo
	surfaceInfo = cmds.createNode("pointOnSurfaceInfo")

	cmds.connectAttr(inputSurface + ".worldSpace", surfaceInfo + ".inputSurface")
	cmds.setAttr(surfaceInfo + ".parameterU", uValue)
	cmds.setAttr(surfaceInfo + ".parameterV", 0.5)

	#creation of rivet matrix
	newMatrix = cmds.createNode("fourByFourMatrix")

	cmds.connectAttr(surfaceInfo + ".positionX", newMatrix + ".in30")
	cmds.connectAttr(surfaceInfo + ".positionY", newMatrix + ".in31")
	cmds.connectAttr(surfaceInfo + ".positionZ", newMatrix + ".in32")
	cmds.connectAttr(surfaceInfo + ".normalizedTangentUX", newMatrix + ".in00")
	cmds.connectAttr(surfaceInfo + ".normalizedTangentUY", newMatrix + ".in01")
	cmds.connectAttr(surfaceInfo + ".normalizedTangentUZ", newMatrix + ".in02")
	cmds.connectAttr(surfaceInfo + ".normalizedTangentVX", newMatrix + ".in10")
	cmds.connectAttr(surfaceInfo + ".normalizedTangentVY", newMatrix + ".in11")
	cmds.connectAttr(surfaceInfo + ".normalizedTangentVZ", newMatrix + ".in12")
	cmds.connectAttr(surfaceInfo + ".normalizedNormalX", newMatrix + ".in20")
	cmds.connectAttr(surfaceInfo + ".normalizedNormalY", newMatrix + ".in21")
	cmds.connectAttr(surfaceInfo + ".normalizedNormalZ", newMatrix + ".in22")

	return newMatrix



