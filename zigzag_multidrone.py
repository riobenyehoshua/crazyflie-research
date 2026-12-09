import time
import math
import msvcrt
import cflib.crtp
from cflib.crazyflie import Crazyflie
from cflib.crazyflie.syncCrazyflie import SyncCrazyflie

# 1. IDENTIFY THE DRONES

# Each drone has its own radio address (URI).
# Add as many drones as you want

URI1 = 'radio://0/60/2M/E7E7E7E7E9'
URI2 = 'radio://0/80/2M/E7E7E7E7E9'
URI3 = 'radio://0/90/2M/E7E7E7E7E9'
URI4 = 'radio://0/70/2M/E7E7E7E7E9'



# 2. INITIALIZE EACH DRONE

def reset_estimator(scf):
    # scf represents whichever drone is passed into this function.

    cf = scf.cf

    # Reset its position estimator.
    cf.param.set_value('kalman.resetEstimation', '1')
    time.sleep(0.1)

    cf.param.set_value('kalman.resetEstimation', '0')
    time.sleep(2)

# 3. DEFINE FUNCTIONS

def takeoff(hlc1, hlc2, hlc3, hlc4):
        hlc1.takeoff(0.5, 2.0)
        hlc2.takeoff(0.5, 2.0)
        hlc3.takeoff(0.5, 2.0)
        hlc4.takeoff(0.5, 2.0)
        
        time.sleep(2.5)  


def landing(hlc1, hlc2, hlc3, hlc4):
        hlc1.land(0, 2.0)
        hlc2.land(0, 2.0)
        hlc3.land(0, 2.0)
        hlc4.land(0, 2.0)

        time.sleep(2.5)  
        hlc1.stop()
        hlc2.stop()
        hlc3.stop()
        hlc4.stop()

def zigzag_circle(hlc1, hlc2, hlc3, hlc4):
      sec = 1.0
      angle = math.pi/4
      
      start_pt1 = (0.5, 0, 1)
      start_pt2 = (0, 0.5, 1)
      start_pt3 = (-0.5, 0, 1)
      start_pt4 = (0, -0.5, 1)

      hlc1.go_to(*start_pt1, 0, sec)
      hlc2.go_to(*start_pt2, 0, sec)
      hlc3.go_to(*start_pt3, 0, sec)
      hlc4.go_to(*start_pt4, 0, sec)

      time.sleep(sec)

      while True:
        for i in range (8):
                if i % 2 == 0:
                        z1 = 1
                        z2 = 1.5

                else:
                        z1 = 1.5
                        z2 = 1
      
                x1 = 0.5*math.cos(angle*i)
                y1 = 0.5*math.sin(angle*i)

                x2 = 0.5*math.cos(angle*i + math.pi/2)
                y2 = 0.5*math.sin(angle*i + math.pi/2)

                x3 = 0.5*math.cos(angle*i + math.pi)
                y3 = 0.5*math.sin(angle*i + math.pi)

                x4 = 0.5*math.cos(angle*i + math.pi*3/2)
                y4 = 0.5*math.sin(angle*i + math.pi*3/2)

                hlc1.go_to(x1, y1, z1, 0, sec)
                hlc2.go_to(x2, y2, z2, 0, sec)
                hlc3.go_to(x3, y3, z1, 0, sec)
                hlc4.go_to(x4, y4, z2, 0, sec)

                time.sleep(sec)

                if msvcrt.kbhit() and msvcrt.getwch().lower() == "q":
                        return


                      
      
# 4. MAIN PROGRAM

def main():

    # Connect to drones
    # scf#s are separate connection objects
    # All connections stay open inside this block.

    with SyncCrazyflie(URI1, cf=Crazyflie(rw_cache='./cache')) as scf1, \
         SyncCrazyflie(URI2, cf=Crazyflie(rw_cache='./cache')) as scf2, \
         SyncCrazyflie(URI3, cf=Crazyflie(rw_cache='./cache')) as scf3, \
         SyncCrazyflie(URI4, cf=Crazyflie(rw_cache='./cache')) as scf4:

        # Initialize each drone separately.
        reset_estimator(scf1)
        reset_estimator(scf2)
        reset_estimator(scf3)
        reset_estimator(scf4)

        # Get the High Level Commander for each drone.
        # This allows us to send flight commands.

        hlc1 = scf1.cf.high_level_commander
        hlc2 = scf2.cf.high_level_commander
        hlc3 = scf3.cf.high_level_commander
        hlc4 = scf4.cf.high_level_commander

# 5. CALL FLIGHT FUNCTIONS
        takeoff(hlc1, hlc2, hlc3, hlc4)

        try:
           zigzag_circle(hlc1, hlc2, hlc3, hlc4)
           
             
        finally:
              landing(hlc1, hlc2, hlc3, hlc4)
             
                  

# 6. START THE PROGRAM

if __name__ == "__main__":

    # Initialize radio communication.
    cflib.crtp.init_drivers()

    # Execute the main function.
    main()