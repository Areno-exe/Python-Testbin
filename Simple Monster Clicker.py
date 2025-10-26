from ursina import *
import random
# Idea is to make GUI elements that click and do stuff
app=Ursina('Simple Monster CLicker')

EXP=0.0
Level=0
EXPreq=10
EXPperClick=1.0
HP=10
HP_Max=10
Attack=2
MonsterMaxHP=25+Level*5
MonsterHP=25

EXP_Display=Text(parent=camera.ui,text=f'EXP:{EXP}/{EXPreq}',color=color.white,x=-.75,scale=2)
Level_Display=Text(parent=camera.ui,text=f'Level:{Level}',color=color.yellow,x=-.75,scale=2,y=-.1)
EXP_button=Button(parent=camera.ui,text='Gain EXP!',color=color.azure,x=0,y=0.1,scale=(0.3, 0.1))
Damage_button=Button(parent=camera.ui,text="I'm a monster rawr",color=color.red,x=0,y=-0.1,scale=(0.3, 0.1))
HP_Bar_bg=Entity(parent=camera.ui,model='quad',color=color.black33,scale=(0.5, 0.04),origin=(-0.5, 0),position=(-0.25, 0.45))
HP_Bar_fg=Entity(parent=HP_Bar_bg,model='quad',color=color.green,scale=(1,1),origin=(-0.5,0),position=(0,0))
HP_Display=Text(parent=HP_Bar_bg,text=f'HP:{HP}/{HP_Max}',color=color.black,scale=(4,30),x=0.3,y=.2,z=-0.1)
MonsterHP_Display=Text(parent=camera.ui,text=f'Monster HP:{MonsterHP}/{MonsterMaxHP}',color=color.red,scale=2,origin=(0,0))

def Check_Level_Up():
	global EXPreq,EXP,Level,HP,HP_Max,EXPperClick,Attack
	while EXP>=EXPreq:
		Level+=1
		level_up_text=Text(parent=camera.ui,text=f'LEVEL {Level}!', scale=3, color=color.yellow,x=.5,y=.5)
		level_up_text.fade_out(duration=3)
		destroy(level_up_text,delay=3)
		EXP-=EXPreq
		EXPreq=Level*2+10
		Level_Display.text=f'Level:{Level}'
		EXP_Display.text=f'EXP:{EXP}/{EXPreq}'
		HP_Max=10+Level*5
		EXPperClick=1+Level*0.25
		Attack=2+Level*0.5
		HP_update(HP_Max)

def HP_update(new_health):
	global HP,HP_Max
	HP=clamp(new_health,0,HP_Max)
	HP_ratio=HP/HP_Max
	HP_Bar_fg.scale_x=HP_ratio
	HP_Display.text=f'HP:{HP}/{HP_Max}'
	if HP_ratio>=0.75:
		HP_Bar_fg.color = color.green
	elif HP_ratio >= 0.4:
		HP_Bar_fg.color = color.yellow
	elif HP_ratio >= 0.2:
		HP_Bar_fg.color=color.orange
	else:
		HP_Bar_fg.color = color.red
	if HP <= 0:
		Defeat_Text=Text(text='DEFEATED!',scale=8,color=color.red,origin=(0,0),position=(0,0),duration=3,ignore_paused=True,always_on_top=True,parent=camera.ui)
		Defeat_Text.fade_out(duration=7.5)
		destroy(Defeat_Text,delay=7.5)

def EXP_button_click(): #Gives EXP_button purpose
	global EXP
	GainEXPtext=Text(parent=camera.ui,text=f'+{EXPperClick:.2f} EXP',scale=2,color=color.green,origin=(0, 0),y=0.4)
	GainEXPtext.fade_out(duration=0.75)
	EXP+=EXPperClick
	EXP_Display.text=f'EXP:{EXP}/{EXPreq}'
	destroy(GainEXPtext,delay=.75)
	Check_Level_Up()

def Monster_Death_Check():
	global MonsterHP,EXP
	if MonsterHP<=0:
		EXP+=5+Level*2
		MonsterHP=MonsterMaxHP
		EXP_Display.text=f'EXP:{EXP}/{EXPreq}'
		MonsterHP_Display.text=f'Monster HP:{MonsterHP}/{MonsterMaxHP}'
		Check_Level_Up()


def Damage_button_click(): #Gives Damage Button Purpose
	global HP,MonsterHP
	Damage=2*random.randint(1,3)
	print(f"Took {Damage} damage.")
	MonsterHP-=Attack
	HP_update(HP-Damage)
	MonsterHP_Display.text=f'Monster HP:{MonsterHP}/{MonsterMaxHP}'
	Monster_Death_Check()

EXP_button.on_click=EXP_button_click
Damage_button.on_click=Damage_button_click
HP_update(HP_Max)

app.run()