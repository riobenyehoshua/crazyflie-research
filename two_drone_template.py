import time
import math
import cflib.crtp
from cflib.crazyflie import Crazyflie
from cflib.crazyflie.syncCrazyflie import SyncCrazyflie

# 1. IDENTIFY THE DRONES

# Each drone has its own radio address (URI).
# Add as many drones as you want

URI1 = 'radio://0/60/2M/E7E7E7E7E9'
URI2 = 'radio://0/80/2M/E7E7E7E7E9'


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

def takeoff(hlc1, hlc2):
        hlc1.takeoff(0.5, 2.0)
        hlc2.takeoff(0.5, 2.0)
        
        time.sleep(2.5)  


def landing(hlc1, hlc2):
        hlc1.land(0.5, 2.0)
        hlc2.land(0.5, 2.0)
    
        time.sleep(2.5)  
        hlc1.stop()
        hlc2.stop()



# 4. MAIN PROGRAM

def main():

    # Connect to BOTH drones.
    # scf1 and scf2 are separate connection objects.
    # Both connections stay open inside this block.

    with SyncCrazyflie(URI1, cf=Crazyflie(rw_cache='./cache')) as scf1, \
         SyncCrazyflie(URI2, cf=Crazyflie(rw_cache='./cache')) as scf2:

        # Initialize each drone separately.
        reset_estimator(scf1)
        reset_estimator(scf2)

        # Get the High Level Commander for each drone.
        # This allows us to send flight commands.

        hlc1 = scf1.cf.high_level_commander
        hlc2 = scf2.cf.high_level_commander

# 5. CALL FLIGHT FUNCTIONS
        takeoff(hlc1, hlc2)
                  

# -------------------------------------------------
# 6. START THE PROGRAM
# -------------------------------------------------

if __name__ == "__main__":

    # Initialize radio communication.
    cflib.crtp.init_drivers()

    # Execute the main function.
    main()