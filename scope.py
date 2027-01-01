import sys
from PyQt5.QtWidgets import (QApplication,QWidget,QVBoxLayout,QHBoxLayout,QLabel,
                             QSpinBox,QGraphicsView,QGraphicsScene)
from PyQt5.QtGui import QColor,QPen
from waves import wave
from replay import measure

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle('Watt-Scope')
window.setStyleSheet('QWidget {background:#122235;color:#eef6ff;font:17px sans-serif}'
                     'QSpinBox {background:#26415a;padding:6px}')
layout = QVBoxLayout(window)
layout.setContentsMargins(24,20,24,20)
layout.addWidget(QLabel('<h2>Watt-Scope &nbsp; / &nbsp; AC power simulation</h2>'))
bar = QHBoxLayout()
layout.addLayout(bar)
lag,harm,delay = QSpinBox(),QSpinBox(),QSpinBox()
for name,box,lo,hi,val in [('Lag (°)',lag,0,180,60),('3rd harmonic (%)',harm,0,100,50),
                           ('Delay (samples)',delay,-5,5,1)]:
    bar.addWidget(QLabel(name))
    box.setRange(lo,hi)
    box.setValue(val)
    bar.addWidget(box)
scene = QGraphicsScene(0,0,940,340)
view = QGraphicsView(scene)
view.setMinimumSize(950,350)
layout.addWidget(view)
status = QLabel()
layout.addWidget(status)


def label(x,y,text,color='#b9d3e8'):
    item = scene.addSimpleText(text)
    item.setBrush(QColor(color))
    item.setPos(x,y)


def refresh():
    scene.clear()
    args = lag.value(),harm.value()/100
    pairs = list(wave(*args,delay=delay.value()))
    result = measure(pairs)
    clean = measure(wave(*args))
    for ms in range(0,41,5):
        x = 100+20*ms
        scene.addLine(x,38,x,300,QPen(QColor('#354a60')))
        label(x-7,305,str(ms))
    label(18,305,'ms')
    label(10,6,'50 Hz     /     4 kHz sampling     /     160 pairs')
    for i,name,base,scale,color in [(0,'V',100,18000,'#5fe8d5'),(1,'A',238,3000,'#ffc370')]:
        label(14,base-11,name,color)
        label(42,base-65,'±'+str(scale//1000))
        scene.addLine(100,base,900,base,QPen(QColor('#587088')))
        for k in range(1,len(pairs)):
            x = 100+5*k
            scene.addLine(x-5,base-60*pairs[k-1][i]/scale,x,base-60*pairs[k][i]/scale,
                          QPen(QColor(color),2))
    status.setText(f"Aligned   {clean['watts']:.3f} W      |      Measured   {result['watts']:.3f} W"
                   f"      |      {result['va']:.3f} VA      |      PF   {result['pf']:.4f}")


for box in lag,harm,delay:
    box.valueChanged.connect(refresh)
refresh()
window.show()
if __name__ == '__main__':
    if '--capture' in sys.argv:
        app.processEvents()
        window.grab().save('Watt-Scope.png')
    else:
        app.exec_()
