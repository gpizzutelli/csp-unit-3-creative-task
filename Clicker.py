from cmu_graphics import *
import math
app.Cookies = 0
app.Cps = 0
app.Tick = 0
app.Seconds = 1
app.Particles = []
app.UsedParticlesG = []
app.UsedParticlesL = []
app.CpsThings = []
app.Upgrades = []
app.DisabledUpgrades = []
app.ClickAmount = 1
app.ThousandFingers = False
app.setMaxShapeCount(100000)

## Sounds

Click = Sound('cmu://1109499/43620830/click1.mp3')
Upgrade = Sound('cmu://1109499/43620858/buyheavenly.mp3')
Buy = Sound('cmu://1109499/43620924/buy1.mp3')

HoverUi = Group()
HoverUiBox = Rect(0,0,85,75,fill='white',border='black')
HoverUi.add(HoverUiBox)
HoverUiText = Label('Cost: 999',0,0)
HoverUiText.centerX = HoverUi.centerX
HoverUiText.centerY = HoverUi.centerY-21.25
HoverUi.add(HoverUiText)
HoverUiText1 = Label('X2 Clicker',0,0)
HoverUiText1.centerX = HoverUi.centerX
HoverUiText1.centerY = HoverUi.centerY
HoverUi.add(HoverUiText1)

Rect(0,0,170,400,fill='royalblue')
Rect(34,0,34,400,fill='cornflowerblue')
Rect(34*3,0,34,400,fill='cornflowerblue')

Rect(0,40,170,35,opacity=50)

Cookies = Label(str(app.Cookies) + ' cookies',85,50,fill='white',size=15)
Cps = Label('per second: ' + str(app.Cps),85,65,fill='white')

Cookie = Group(Circle(85,200,60,fill=gradient('tan','tan',rgb(110,74,12))),Polygon(85,170,94,178,85,194,70,187,68,173),Polygon(102,228,112,233,104,241),Polygon(54,217,39,227,55,240))
Cookie.oW = Cookie.width
Cookie.oH = Cookie.height

##Shop Ui
def AssembleButton(Button,Cost,Cps,Name):
    ButtonLabel = Label(Name,100,100)
    ButtonLabel.centerX = Button.centerX
    ButtonLabel.centerY = Button.centerY-10
    Button.Amount = 0
    Button.Cps = Cps
    Button.Cost = Cost
    ButtonCost = Label('Cost:' + str(Button.Cost),100,100)
    ButtonCost.centerX = Button.centerX
    ButtonCost.centerY = Button.centerY+10
    Button.CostLabel = ButtonCost
    ButtonGroup = Button.add(ButtonLabel,ButtonCost)
    app.CpsThings.append(Button)

Rect(170,0,400-170,400)
ClickerButton = Group(Rect(250,40,100,40,fill='white'))
AssembleButton(ClickerButton,15,0.1,'Clicker')


GrandmaButton = Group(Rect(250,90,100,40,fill='white'))
AssembleButton(GrandmaButton,100,1,'Grandma')

FarmButton = Group(Rect(250,90,100,40,fill='white'))
AssembleButton(FarmButton,1100,8,'Farm')

MineButton = Group(Rect(250,90,100,40,fill='white'))
AssembleButton(MineButton,12000,47,'Mine')



CenterY = 60
for i in app.CpsThings:
    i.centerY = CenterY
    CenterY += 50

# Upgrades
def AssembleUpgrade(Upgrade,Cost,Function,Target,AmountNeeded,Icon):
    Upgrade.Cost = Cost
    Upgrade.Func = Function
    Upgrade.active = False
    Upgrade.visible = False
    Upgrade.AmountNeeded = AmountNeeded
    Icon.width = 25
    Icon.height = 25
    Icon.centerX = Upgrade.centerX
    Icon.centerY = Upgrade.centerY
    Upgrade.Target = Target
    Upgrade.add(Icon)
    app.DisabledUpgrades.append(Upgrade)


    
ClickerUpgrade1 = Group(Rect(250,5,30,30,fill='white'))
ClickerUpgrade1.Desc = 'X2 Clicker Cps & Click Amount'
def CU1F():
    ClickerButton.Cps *= 2
    app.ClickAmount *= 2
ClickerIcon = Polygon(200,0,300,250,225,250,225,400,175,400,175,250,100,250,rotateAngle=-45)
AssembleUpgrade(ClickerUpgrade1,100,CU1F,ClickerButton,1,ClickerIcon)

ClickerUpgrade2 = Group(Rect(250,5,30,30,fill='white'))
ClickerUpgrade2.Desc = 'X2 Clicker Cps & Click Amount'
def CU2F():
    ClickerButton.Cps *= 2
    app.ClickAmount *= 2
Icon1 = Polygon(200,0,300,250,225,250,225,400,175,400,175,250,100,250,rotateAngle=-45)
Icon1.fill = 'pink'
AssembleUpgrade(ClickerUpgrade2,500,CU2F,ClickerButton,1,Icon1)

ClickerUpgrade3 = Group(Rect(250,5,30,30,fill='white'))
ClickerUpgrade3.Desc = 'X2 Clicker Cps & Click Amount'
def CU3F():
    ClickerButton.Cps *= 2
    app.ClickAmount *= 2
Icon3 = Polygon(200,0,300,250,225,250,225,400,175,400,175,250,100,250,rotateAngle=-45)
Icon3.fill = 'blue'
AssembleUpgrade(ClickerUpgrade3,10000,CU3F,ClickerButton,10,Icon3)

ClickerUpgrade4 = Group(Rect(250,5,30,30,fill='white'))
ClickerUpgrade4.Desc = '+0.1 per non Clicker building'
def CU4F():
    app.ThousandFingers = True
Icon4 = Polygon(200,0,300,250,225,250,225,400,175,400,175,250,100,250,rotateAngle=-45)
Icon4.fill = 'orange'
AssembleUpgrade(ClickerUpgrade4,100000,CU4F,ClickerButton,25,Icon4)


GrandmaUpgrade1 = Group(Rect(250,5,30,30,fill='white'))
GrandmaUpgrade1.Desc = 'X2 Grandma Cps'
def GU1F():
    GrandmaButton.Cps *=2
Icon4 = Group(Circle(200,250,150,fill='wheat'),Circle(200,100,100,fill='grey'),Circle(325,165,90,fill='grey'),Circle(400-325,165,90,fill='grey'))
AssembleUpgrade(GrandmaUpgrade1,1000,GU1F,GrandmaButton,1,Icon4)

def AssembleGrandmothers():
    colors = ['pink','blue','orange','gold','green','black','red','green','blue','brown','yellow','black','blue','grey']
    color = 0
    cost = 5000
    amount = 25
    for i in range(13):
        GrandmaUpgrade = Group(Rect(250,5,30,30,fill='white'))
        GrandmaUpgrade.Desc = 'X2 Grandma Cps'
        Icon = Group(Circle(200,250,150,fill='wheat'),Circle(200,100,100,fill='grey'),Circle(325,165,90,fill='grey'),Circle(400-325,165,90,fill='grey'))
        Icon.fill = colors[color]
        AssembleUpgrade(GrandmaUpgrade,cost,GU1F,GrandmaButton,amount,Icon)
        cost *= 10
        if amount == 25:
            amount += 25
        else:
            amount += 50
        color += 1
AssembleGrandmothers()

FarmUpgrade1 = Group(Rect(250,5,30,30,fill='white'))
FarmUpgrade1.Desc = 'X2 Farm Cps'
def FU1F():
    FarmButton.Cps *= 2
Icon5 = Group(Rect(190,100,20,300),
Rect(100,80,200,20),
Rect(100,0,20,80),
Rect(190,0,20,80),
Rect(280,0,20,80))
Icon5.rotateAngle = -45
AssembleUpgrade(FarmUpgrade1,11000,FU1F,FarmButton,1,Icon5)

def AssembleFarms():
    colors = ['pink','blue','orange','gold','green','black','red','green','blue','brown','yellow','black','blue','grey']
    color = 0
    cost = 5000
    amount = 25
    for i in range(13):
        FarmUpgrade = Group(Rect(250,5,30,30,fill='white'))
        FarmUpgrade.Desc = 'X2 Farm Cps'
        Icon = Group(Rect(190,100,20,300),
        Rect(100,80,200,20),
        Rect(100,0,20,80),
        Rect(190,0,20,80),
        Rect(280,0,20,80))
        Icon.rotateAngle = -45
        Icon.fill = colors[color]
        AssembleUpgrade(FarmUpgrade,cost,FU1F,FarmButton,amount,Icon)
        cost *= 10
        if amount == 25:
            amount += 25
        else:
            amount += 50
        color += 1
AssembleFarms()
    

def UpgradeCheck():
    for Upgrade in app.DisabledUpgrades:
        if Upgrade.Cost != 0:
            if Upgrade.Target.Amount >= Upgrade.AmountNeeded:
                Upgrade.visible = True
                app.Upgrades.append(Upgrade)
                app.DisabledUpgrades.remove(Upgrade)
    CenterStart = 265
    for i in app.Upgrades:
        i.centerX = CenterStart
        CenterStart += 40
    if app.ThousandFingers:
        CpsGain = 0
        for Building in app.CpsThings:
            if app.CpsThings.index(Building) != 0:
                CpsGain += (Building.Amount*0.1)
        ClickerButton.Cps = 8+CpsGain
        app.ClickAmount = math.floor(8+CpsGain)


def lerp(a,b,t):
    return a + t * (b - a)

def onStep():
    app.Tick += 1
    if app.Cps != 0:
        if 30*(1/app.Cps) <= app.Tick and app.Cps < 1:
            app.Cookies += 1
            app.Tick=0
        elif app.Cps >= 1:
            app.Cookies += app.Cps/30
    CookieAnim(Cookie,0)
    Cookies.value = str(math.floor(app.Cookies)) + ' cookies'
    Cps.value = 'per second: ' + str(math.floor(app.Cps*10)/10)
    ParticleHandler()
    
def CookieAnim(Obj,offset):
    if Obj.width != 120:
        Obj.width = lerp(Obj.width,Cookie.oW,0.1)
        Obj.height = lerp(Obj.height,Cookie.oH,0.1)
    
def onMousePress(mouseX, mouseY):
    app.Cps = 0
    
    if len(app.Upgrades) != 0:
        for i in app.Upgrades:
            if i.hits(mouseX,mouseY) and app.Cookies >= i.Cost:
                Upgrade.play()
                i.Func()
                app.Cookies -= i.Cost
                i.Cost = 0
                i.visible = False
                app.Upgrades.remove(i)
                
                
    for i in app.CpsThings:
        if i.hits(mouseX,mouseY) and app.Cookies >= i.Cost:
            Buy.play()
            i.Amount += 1
            app.Cookies -= i.Cost
            i.Cost = math.ceil((i.Cost*1.15))
            i.CostLabel.value = 'Cost:' + str(i.Cost)
        app.Cps += (i.Amount*i.Cps)
            
            
            
    if Cookie.hits(mouseX,mouseY):
        app.Cookies += app.ClickAmount
        Cookie.width = 130
        Cookie.height = 130
        makeCookieParticles(mouseX,mouseY)
    
    UpgradeCheck()
        
def makeCookieParticles(x,y):
    if len(app.Particles) + len(app.UsedParticlesG) + len(app.UsedParticlesL) <= 50:
        p1 = Group(Circle(85,200,60,fill=gradient('tan','tan',rgb(110,74,12))),Polygon(85,170,94,178,85,194,70,187,68,173),Polygon(102,228,112,233,104,241),Polygon(54,217,39,227,55,240))
        p1.width = 25
        p1.height = 25
    
        p2= Label('+'+str(app.ClickAmount),10,10,fill='white')
    
        p1.centerX = x
        p1.centerY = y
    
        p2.centerX = x
        p2.centerY = y

    
        p1.vX = randrange(-5,5)
        p1.vY = randrange(-10,0)
    
        p2.vX = randrange(-2,2)
        p2.vY = -11
        app.Particles.append(p1)
        app.Particles.append(p2)
    elif len(app.UsedParticlesG)>=1 and len(app.UsedParticlesL)>=1:
        p1 = app.UsedParticlesG.pop(0)
        p2 = app.UsedParticlesL.pop(0)
        p1.visible = True
        p2.visible = True
        p1.opacity = 100
        p2.opacity = 100
        p1.centerX = x
        p1.centerY = y
    
        p2.centerX = x
        p2.centerY = y
        
        p2.value = '+'+str(app.ClickAmount)

    
        p1.vX = randrange(-5,5)
        p1.vY = randrange(-10,0)
    
        p2.vX = randrange(-2,2)
        p2.vY = -11
        app.Particles.append(p1)
        app.Particles.append(p2)
    


def ParticleHandler():
    for i in app.Particles:
        if i.opacity > 5:
            i.centerY += i.vY
            i.centerX += i.vX
            if i.vY < -10:
                pass
            else:
                i.vY = lerp(i.vY,10,0.1)
                i.vX = lerp(i.vX,0,0.05)
            i.opacity = lerp(i.opacity,0,0.1)
        else:
            i.visible = False
            app.Particles.remove(i)
            if isinstance(i,Label):
                app.UsedParticlesL.append(i)
            else:
                app.UsedParticlesG.append(i)
def onKeyPress(key):
    if key == 'space':
        onMousePress(80,200)
    if key == 'j':
        app.Cookies *= 2
            
def onMouseMove(mouseX,mouseY):
    if HoverUi.visible == True:
        HoverUi.visible = False
    for Upgrade in app.Upgrades:
        if Upgrade.hits(mouseX,mouseY):
            HoverUi.visible = True
            HoverUi.centerY = mouseY + 37.5
            HoverUi.toFront()
            HoverUiText.value = 'Cost:' + str(Upgrade.Cost)
            HoverUiText1.value = Upgrade.Desc
            HoverUiBox.width = len(Upgrade.Desc)*7
            HoverUiBox.centerX = HoverUiText.centerX
            HoverUi.centerX = mouseX - (HoverUiBox.width/2)

cmu_graphics.run()
