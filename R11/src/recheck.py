from pathlib import Path
s=Path('src/verify.py').read_text().split("if __name__")[0]
s=s.replace("ii,jj=np.array([(i,j) for i in range(count) for j in range(i+1,len(data))]).T","changed={'W_brake_strap','10_twin_servo_palm','PAD_socket','CAM_14_20_deck','MAG_puck_carrier','HOOK_frame'}\n ii,jj=np.array([(i,j) for i in range(count) for j in range(i+1,len(data)) if keys[i] in changed or keys[j] in changed or keys[i].startswith('Vision_insert') or keys[j].startswith('Vision_insert')]).T")
exec(s)
for name in TOOLS:
 print(name,'rechecked all pairs involving wrist band, camera inserts or relieved tool interface',flush=True)
 run(25,name)
