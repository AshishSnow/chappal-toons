import sys, time; sys.path.insert(0, '.')
import toon3d as T
T.reset(); T.room(); T.lights()
T.character('kid', (-0.75, 0.0), 0.2, 'grin', 'out')
T.character('dad', (0.35, 0.75), -0.15, 'angry', 'ears')
T.character('mom', (1.75, 1.2), -0.35, 'worried', 'ears')
T.camera((0.3, -6.6, 1.75), (0.45, 0.8, 1.25), lens=34, fstop=4.0)
import bpy; bpy.context.scene.render.resolution_percentage = int(sys.argv[-1])
t = time.time(); T.render('/home/claude/chappal-toons/engine3d/out/style_frame.png', 32); print('TIME', time.time() - t)
