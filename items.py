import os
import sys
import subprocess

def auto_install_dependencies():
    """Checks for mutagen and automatically installs it if missing."""
    try:
        import mutagen
        print("[System] Mutagen library already present. Skipping installation.")
    except ImportError:
        print("[System] Mutagen library missing. Installing now...")
        try:
            # Runs 'pip install mutagen' silently in the background
            subprocess.check_call([sys.executable, "-m", "pip", "install", "mutagen"])
            print("[System] Mutagen successfully installed!")
        except Exception as e:
            print(f"[Error] Failed to auto-install mutagen: {e}")
            print("Please run 'pip install mutagen' manually in your command prompt.")
            sys.exit(1)

def fix_tag_encoding(text_list):
    """Converts common Latin-1 misencoded ID3 tag arrays back to Chinese (GBK)."""
    if not text_list or not isinstance(text_list, list):
        return text_list
        
    text = text_list[0] # ID3 text strings are usually wrapped in a list
    if not isinstance(text, str):
        return text_list
        
    try:
        restored = text.encode('latin-1').decode('gbk')
        return [restored]
    except (UnicodeEncodeError, UnicodeDecodeError):
        return text_list

def repair_mp3_metadata(target_directory):
    # These imports happen inside the function AFTER we ensure the library is installed
    from mutagen.mp3 import MP3
    from mutagen.id3 import ID3, TIT2, TPE1, TALB, ID3NoHeaderError

    print(f"\n[Running Scan] Targets locked on: {target_directory}")
    print("--------------------------------------------------")
    
    processed_count = 0
    fixed_count = 0

    for root, dirs, files in os.walk(target_directory):
        for file_name in files:
            if file_name.lower().endswith('.mp3'):
                processed_count += 1
                file_path = os.path.join(root, file_name)
                
                try:
                    audio = MP3(file_path, ID3=ID3)
                    tags = audio.tags
                    if tags is None:
                        continue
                        
                    tags_changed = False
                    
                    # 1. Title Tag Restoration
                    if 'TIT2' in tags:
                        old_title = tags['TIT2'].text
                        new_title = fix_tag_encoding(old_title)
                        if old_title != new_title:
                            tags['TIT2'] = TIT2(encoding=3, text=new_title)
                            tags_changed = True
                            print(f"[FIXED TITLE] Filename: {file_name} -> Tag: {new_title[0]}")

                    # 2. Artist Tag Restoration
                    if 'TPE1' in tags:
                        old_artist = tags['TPE1'].text
                        new_artist = fix_tag_encoding(old_artist)
                        if old_artist != new_artist:
                            tags['TPE1'] = TPE1(encoding=3, text=new_artist)
                            tags_changed = True

                    # 3. Album Tag Restoration
                    if 'TALB' in tags:
                        old_album = tags['TALB'].text
                        new_album = fix_tag_encoding(old_album)
                        if old_album != new_album:
                            tags['TALB'] = TALB(encoding=3, text=new_album)
                            tags_changed = True

                    if tags_changed:
                        audio.save()
                        fixed_count += 1

                except ID3NoHeaderError:
                    continue
                except Exception:
                    pass

                if processed_count % 500 == 0:
                    print(f"[PROGRESS] Checked {processed_count} audio files...")

    print("--------------------------------------------------")
    print("Execution Finished!")
    print(f"Total Audio Tracks Checked: {processed_count}")
    print(f"Total Tag Glitches Corrected: {fixed_count}")

if __name__ == "__main__":
    # Step 1: Handle the pip installation automatically
    auto_install_dependencies()
    
    # Step 2: Define your permanent Bookworm path here
    TARGET = r"C:\《书虫》1-6级 149本PDF+音频（全套）"
    
    if os.path.exists(TARGET):
        repair_mp3_metadata(TARGET)
    else:
        print(f"\n[Warning] Target folder not found at: {TARGET}")
        print("If you moved the folder, edit the 'TARGET' path at the bottom of the script.")
