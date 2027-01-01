import os
os.environ['QT_QPA_PLATFORM']='offscreen'
import scope
assert '5.167 W' in scope.status.text()
scope.delay.setValue(0)
assert scope.status.text().count('6.001 W')==2
scope.harm.setValue(0)
scope.lag.setValue(0)
assert '1.0000' in scope.status.text()
print('PASS live Qt controls')
