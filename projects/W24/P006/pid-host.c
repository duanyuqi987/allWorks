/* Test math in the upstream ESP-Drone PID and low-pass filter on the host. */
#include <assert.h>
#include <math.h>
#include <stdio.h>

#include "pid.h"

static void check_step(void)
{
    PidObject controller = {0};
    pidInit(&controller, 10.0f, 2.0f, 1.0f, 0.0f, 0.1f, 100.0f, 10.0f, false);
    const float step = pidUpdate(&controller, 9.0f, true);
    assert(fabsf(step - 2.1f) < 0.0001f);
    printf("step_output=%.3f\n", step);
}

static void check_limits_and_reset(void)
{
    PidObject controller = {0};
    pidInit(&controller, 10.0f, 2.0f, 1.0f, 0.0f, 0.1f, 100.0f, 10.0f, false);
    pidSetIntegralLimit(&controller, 0.5f);
    controller.outputLimit = 3.0f;
    for (int index = 0; index < 100; ++index) {
        assert(pidUpdate(&controller, 0.0f, true) == 3.0f);
    }
    assert(controller.integ == 0.5f);
    printf("limit_output=3.000 integral=%.3f", controller.integ);
    pidReset(&controller);
    assert(pidUpdate(&controller, 10.0f, true) == 0.0f);
    puts(" reset_output=0.000");
}

int main(void)
{
    check_step();
    check_limits_and_reset();
    return 0;
}
