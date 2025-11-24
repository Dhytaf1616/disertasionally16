t_0=0.00 #detik
t_1=0.01 #detik


a_1=2.442 #sensoracc1
a_2=-0.665 #sensoracc2
a_3=1.882 #sensoracc3
a_4=-0.140 #sensoracc4
a_5=1.145 #sensoracc5
a_6=1.145 #sensoracc6

acc_1=a_1*9800
acc_2=a_2*9800
acc_3=a_3*9800
acc_4=a_4*9800
acc_5=a_5*9800
acc_6=a_6*9800

v_1=acc_1*(t_1-t_0)
v_2=acc_2*(t_1-t_0)
v_3=acc_3*(t_1-t_0)
v_4=acc_4*(t_1-t_0)
v_5=acc_5*(t_1-t_0)
v_6=acc_6*(t_1-t_0)

disp_1=v_1*(t_1-t_0)
disp_2=v_2*(t_1-t_0)
disp_3=v_3*(t_1-t_0)
disp_4=v_4*(t_1-t_0)
disp_5=v_5*(t_1-t_0)
disp_6=v_6*(t_1-t_0)

