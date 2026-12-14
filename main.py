import os

ENTRY = """LOCK PIP, original courier
1 SHEET front/side/3-4/back,6 faces,4 poses,hands. Anchors verbatim: round face,amber eyes,teal bob/white streak,red scarf,mustard coat,navy shorts,cream boots; palette teal/mustard/red/cream; 4-head body. Reject 2+ missing.
2 LOCK refs=sheet+best frame; seed=base+shot#; same model,LoRA/adapter .75 if any; wardrobe/props/set/light fixed; vary 1/gen. End held pose; next=image-to-video(last frame) or match-cut action.
3 VOICE one profile: actor/TTS,pitch,150wpm,accent,mic/room. Dialogue first; +.2s start,.3s pause; lip-sync last,shut m/b/p. Dialogue-12dB,ambience-28,music-20 ducked; SFX on action +-1f.
4 FINISH gen720p; inpaint drifted face/hands/scarf; deflicker; 24fps if stutter; 2x upscale last; 1080p H.26416Mbps,AAC320k,-14LUFS.
5 "[CHAR anchors][action/expression][camera/lens/move][place/light][style:flat2D bold line] neg:extra fingers,changed hair/outfit,new face,text,morph" FIX drift up-ref/LoRA,outfit repeat,flicker shorten,lips resync,hands inpaint."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
