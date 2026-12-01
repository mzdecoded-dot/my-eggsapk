import sys,re
# Adds notification + exact-alarm permissions to the generated AndroidManifest.xml
p=sys.argv[1]
s=open(p,encoding="utf8").read()
perms=["android.permission.POST_NOTIFICATIONS","android.permission.SCHEDULE_EXACT_ALARM","android.permission.RECEIVE_BOOT_COMPLETED","android.permission.VIBRATE"]
add=""
for q in perms:
    if q not in s:
        add+='    <uses-permission android:name="%s" />\n'%q
if add:
    s=s.replace("<application",add+"    <application",1)
open(p,"w",encoding="utf8").write(s)
print("manifest patched:",[q for q in perms if q in s])
