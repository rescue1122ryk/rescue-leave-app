# Run by the build after "npx cap add android": copies the icons and adds one launcher icon per function
import pathlib, shutil

here = pathlib.Path('android-res')
main = pathlib.Path('android/app/src/main')

for d in here.iterdir():
    if d.is_dir() and (d.name.startswith('mipmap') or d.name == 'values'):
        shutil.copytree(d, main / 'res' / d.name, dirs_exist_ok=True)

java = main / 'java/com/rescue1122/leave/MainActivity.java'
assert java.exists(), 'MainActivity.java not found'
shutil.copy(here / 'MainActivity.java', java)

alias = """
        <activity-alias android:name=".%s" android:targetActivity=".MainActivity" android:exported="true"
            android:label="%s" android:icon="@mipmap/%s" android:roundIcon="@mipmap/%s">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity-alias>
"""
items = [('OpenLeave', 'Leave', 'ic_leave'), ('OpenShort', 'Short Leave', 'ic_short'),
         ('OpenEc', 'EC Saver', 'ic_ec'), ('OpenNotices', 'Notices', 'ic_notices')]
manifest = main / 'AndroidManifest.xml'
text = manifest.read_text()
assert '</application>' in text
text = text.replace('</application>', ''.join(alias % (n, l, i, i) for n, l, i in items) + '    </application>')
manifest.write_text(text)
print('Icons added')
