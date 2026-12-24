"""Numarali PNG karelerini sessiz H.264 MP4 yapar, sonra dosyayi geri acip olcer.
blender -b --factory-startup -P mp4.py -- kare_klasoru cikti.mp4"""
import bpy, sys, os
src, dst = sys.argv[sys.argv.index('--')+1:][:2]; fs = sorted(f for f in os.listdir(src) if f.endswith('.png'))
S = bpy.context.scene; im = bpy.data.images.load(os.path.join(src, fs[0])); W, H = im.size
S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage, S.render.fps = W, H, 100, 24
S.view_settings.view_transform = 'Standard'; S.frame_start, S.frame_end = 1, len(fs)
q = S.sequence_editor_create(); st = q.strips.new_image('kare', os.path.join(src, fs[0]), 1, 1)
for f in fs[1:]: st.elements.append(f)
st.frame_final_duration = len(fs)
r = S.render; r.image_settings.media_type = 'VIDEO'; r.image_settings.file_format = 'FFMPEG'; r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'
r.ffmpeg.constant_rate_factor = 'PERC_LOSSLESS'; r.ffmpeg.ffmpeg_preset = 'GOOD'; r.ffmpeg.gopsize = 24; r.ffmpeg.audio_codec = 'NONE'; r.use_file_extension = False; r.filepath = dst
bpy.ops.render.render(animation=True)
c = bpy.data.movieclips.load(dst); print('MP4', os.path.basename(dst), tuple(c.size), 'kare', c.frame_duration, 'fps', round(c.fps, 3), 'sure', round(c.frame_duration/c.fps, 3), 's', os.path.getsize(dst)//1024, 'KB')
