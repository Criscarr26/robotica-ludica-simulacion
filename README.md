# Modeling and Simulation in Educational Robotics

This repository studies how modeling and simulation support educational robot
competitions. It analyzes RoboLiga Virtual SoccerSim in Webots and a Webots
four-wheel robot modeling tutorial. It also includes a small, runnable,
standard-library differential-drive simulation. The local program is an
educational kinematics example; it is not the SoccerSim simulator or a replica
of the video demonstrations.

The source research document was dated August 4, 2026, for the educational
robotics area of an Intelligent Robotics assignment in the Artificial
Intelligence Technology program at ITLA.

## Problem and purpose

Educational robotics uses play, competition, and exploration to teach
computational thinking and collaboration. Its success is measured by
participation and transfer of learning, while industrial robotics emphasizes
productivity, precision, and repeatability. Educational platforms typically
have fewer degrees of freedom and a lower entry cost, which makes their models
tractable to simulate. A two-motor differential-drive robot, for example, has a
closed-form kinematic model that can be integrated in real time.

| Dimension | Industrial robotics | Educational robotics |
|---|---|---|
| Main goal | Productivity, precision, repeatability | Motivation, computational thinking, collaboration |
| Dominant constraint | Cycle time, tolerance (µm) | Entry cost, learning curve |
| Measure of success | OEE, throughput | Participation, transfer of learning |
| Complexity of the robot | High (6+ DOF, non-linear dynamics) | Deliberately low (typically 2 DOF) |

The research asks whether a documented resource covers both **robot modeling**
and **simulation**, rather than presenting only an animation. RoboLiga
Virtual's Webots-based RoboCupJunior Soccer simulation is the primary resource;
a Webots four-wheel robot tutorial complements it by demonstrating scene and
device construction.

## Selected resources

| Resource | Details |
|---|---|
| Primary video | [RoboLiga Virtual 2023: Robot Soccer in Webots R2023a](https://www.youtube.com/watch?v=2mApsVk3mqA), Spanish; RoboLiga Virtual Latin American Sumo, Robot Soccer, and RoboCup Rescue championship |
| Official event | [RoboLiga Virtual](https://virtual.roboliga.ar/) |
| Primary source code | [GIRA/rcj-soccer-sim](https://github.com/GIRA/rcj-soccer-sim) |
| Simulator | Webots R2023a (Cyberbotics Ltd.) |
| Modeling tutorial | Elian Pérez, [Tutorial 6: Four-Wheel Robot — Webots](https://www.youtube.com/watch?v=4Q7-1Gg4zLY), February 13, 2021, Spanish |
| Peer-reviewed study | Martins, Matejov, and Šuppa, [Moving robotics competitions virtual](https://doi.org/10.3389/frobt.2022.915322) (2022) |
| Official SoccerSim code | [RoboCupJunior TC repository](https://github.com/RoboCupJuniorTC/rcj-soccersim) |
| Documentation | [RCJ SoccerSim documentation](https://robocupjuniortc.github.io/rcj-soccersim/) |
| Other references | [Webots](https://cyberbotics.com), [Open Roberta Lab](https://lab.open-roberta.org), [simulation rules](https://robocupjuniortc.github.io/soccer-rules-simulation/rules.html), and [Webots introduction in Spanish](https://www.youtube.com/watch?v=zdLL8uPx8L8) |

**Why these two videos.** Each one covers a different half of the question. The tutorial builds the model: it defines
the geometry of the body, mounts the wheel actuators and adds the sensors in the Webots scene tree. The championship
shows a finished model running in real competition. RoboLiga Virtual is the Latin American adaptation of the official
RoboCupJunior simulator, with *proxy* controllers that let teams program in any language, and it has Sumo, Soccer and
Rescue events in children (9–12), youth (13–18) and open categories. Its organizers state that the physics engine
includes friction and collisions, to the point that robots tip over, get stuck and stand up again: it is a dynamic
simulation, not an animation.

The simulation resource specifies geometric, physical, kinematic, and sensor
models in Webots PROTO files and peer-reviewed documentation. It runs those
models with collision detection and friction, rules, an automatic referee, and
exportable results. The event's use in international competitions also offers
evidence beyond a static demonstration.

## Robot model analyzed

The simulated robot is an 8 × 8 × 8 cm cube with two independently driven
wheels and no kicker. A student program controls each motor's angular velocity
in radians per second. The cube intentionally simplifies the varying bodies of
physical competition robots, reducing collision-computation cost without
undermining the teaching objective.

For wheel radius `R`, wheel separation `L`, and right/left wheel angular speeds
`ωR` and `ωL`, the differential-drive model is:

```text
v = R(ωR + ωL) / 2
ω = R(ωR - ωL) / L
ẋ = v cos θ,  ẏ = v sin θ,  θ̇ = ω
```

The non-holonomic constraint `ẋ sin θ - ẏ cos θ = 0` means the robot cannot
move sideways. To steer toward a target, a PID orientation correction `u` can
be applied with opposite signs to the wheel commands:

```text
u = Kp eθ + Ki ∫eθ dt + Kd deθ/dt
ωR = vbase + u,  ωL = vbase - u
```

The sum of the wheel speeds governs the advance and their difference governs the turn. This couples the robot's pose
and control: it cannot reach every pose by
straight-line interpolation, so students must plan maneuvers to approach the
ball.

### Sensors and cooperation

| Sensor | Purpose | Uncertainty or limitation |
|---|---|---|
| GPS | Absolute robot position | Added noise |
| Compass | Orientation vector relative to device north | Added noise |
| Four ultrasonic sensors | Detect opponents, one per side | Uncertainty interpolates from 0% at minimum range to 5% at maximum range |
| Ball IR receiver | Detect a nearby ball's infrared emitter | Other robots can occlude the signal |
| Lidar (technical challenges only) | Detect robots blocking the goal | Not specified |

Early versions exposed exact ball and robot positions through a supervisor
channel. The authors removed this ground truth and made teams rely on noisy,
short-range sensors. Limiting the ball's infrared range makes it structurally
difficult for one robot to observe the whole game, encouraging the team to
exchange information and reconstruct the game state. This uses a physical
constraint to motivate collaboration instead of relying on an arbitrary rule.

## Simulation environment

Webots is a cross-platform, open-source robot simulator maintained by
Cyberbotics since 1998. It provides robots, sensors, actuators, and materials,
and supports Python, Java, C, and C++ controllers. SoccerSim adapts Webots'
`soccer.wbt` demonstration world to RoboCupJunior rules. The cited competition
demonstrations used R2021a and R2021b; the selected RoboLiga video uses R2023a.

| Setting | Value |
|---|---|
| Field | 1.50 × 1.30 m, flat, with perimeter walls |
| Robots per team | 3 (the physical competition has 2) |
| Match | 20 minutes, two 10-minute halves |
| Neutral points | 7 |
| Lack-of-progress threshold | 15 seconds |
| Maximum time in penalty area | 15 seconds |

### Referee, communication, and results

An object supervisor in Webots acts as an automatic referee. Written in Python
3 with object-oriented separation of responsibilities, it emits timestamped
events such as `MATCH_START`, `MATCH_FINISH`, `KICKOFF`, `GOAL`,
`LACK_OF_PROGRESS`, and `INSIDE_PENALTY_FOR_TOO_LONG`. A central extensible
handler serializes events as JSON Lines in a replay log. The same event stream
can feed an HTML5 viewer with navigable timestamps, an audit log, and external
consumers without coupling the referee to any one client. The repository also
reports continuous-integration checks for style and referee unit tests.

Robots use Emitter and Receiver devices on separate team channels. Video can be
exported as MP4 or HTML5. Headless execution in Docker can parallelize a
tournament across machines.

## Empirical validation reported by the source

| Event | Registered teams | Participating teams | Countries |
|---|---:|---:|---:|
| SoccerSim @ RoboCup Worldwide 2021 | 61 | 39 | 17 |
| SoccerSim Demo 2021 | 50 | 41 | 18 |
| RCJ Soccer virtual poster session 2020 | 20 | 20 | 9 |
| RCJ Soccer 2019 physical reference | 60 | 53 | 23 |

In a follow-up survey with 34 responses from about 60 teams, the event received
an average rating of 8.11/10 and an average recommendation likelihood of
8.85/10. On future participation, 80% said yes and 20% said conditionally; no
respondent said no. The analysis interprets the more than twofold participation
increase from the virtual poster session to the free simulation competition as
evidence that competitive challenge, more than virtual delivery alone, drives
participation: simulation works as a teaching substitute when it keeps the structure of a challenge, and fails when it
becomes a passive demonstration. This is a reported interpretation of the source, not a result
from this repository's new simulator.

## Comparison with alternatives

| Tool | Focus | Explicit model | 3D physics | Cost | Entry barrier |
|---|---|---:|---:|---|---|
| SoccerSim / Webots | Competitive robot soccer | Yes (PROTO and kinematics) | Yes (ODE) | Free | Medium |
| Open Roberta Lab | Block-based LEGO, mBot, and micro:bit education | No | No (2D) | Free | Very low |
| Erebus (RCJ Rescue) | Rescue simulation on Webots | Yes | Yes | Free | Medium |
| RCJA SoccerSim (Australia) | Browser soccer with blocks/JavaScript | No | No (top-down 2D) | Free | Very low |
| Junior Cup Simulator (Iran) | 3D soccer with four omnidirectional wheels | Yes | Yes | Free | High |

Open Roberta Lab is accessible for introducing computational thinking but
doesn't expose geometric, dynamic, or sensor-noise parameters for engineering
modeling. The Iranian simulator provides richer omnidirectional kinematics but
is harder to control and runs the robot code separately from the simulator.
SoccerSim balances a formal model with an approachable control task.

## Local runnable example

The included program integrates constant wheel speeds using the exact planar
constant-twist equations. It is deterministic and uses only the Python standard
library; it does not reproduce Webots physics, sensors, SoccerSim rules, or
competition outcomes.

```powershell
python -m robotics_sim
python -m unittest discover -s tests -v
```

The demonstration drives straight, turns in place, and continues straight. The
simulator accepts wheel angular velocities and elapsed time in SI units. It
rejects invalid geometry, non-finite inputs, and negative time intervals.

## Setup, stack, and structure

- Python 3.10 or later; no third-party packages.
- `robotics_sim/simulator.py`: pose and differential-drive kinematics.
- `robotics_sim/__main__.py`: repeatable demonstration command.
- `tests/test_simulator.py`: standard-library unit tests.
- This README: research analysis and model assumptions.

Run from the repository root. No credentials, services, or datasets are needed.

## Simulation limitations

1. Webots uses ODE and approximated Coulomb friction; wheel contact, fine
   slipping, and wear differ from hardware. PID gains rarely transfer directly.
2. The researched simulator accepts motor angular velocity as a direct command;
   a physical DC motor adds electrical and mechanical time constants, dead
   zones, gearbox backlash, and current saturation.
3. The simulated field (1.50 × 1.30 m) differs from the physical field
   (1.93 × 1.32 m), and the simulated robots have no kicker. Strategies are not
   directly portable to physical competition.
4. The ultrasonic uncertainty model's linear 0%–5% range doesn't represent
   angle of incidence, material absorption, or multiple echoes.
5. Simulation removes hardware failures, which are part of learning
   electromechanical debugging, assembly tolerances, and energy management.

SoccerSim is useful for high-level strategy, perception, and control, not a
replacement for physical construction. The local example is even narrower: it
only demonstrates kinematics and has no collision, sensor, noise, or actuator
model.

## Conclusions and next steps

Educational robotics is well suited to simulation because common platforms use
closed-form kinematics, few degrees of freedom, and measurable outcomes such as
goals, elapsed time, and passes. SoccerSim illustrates a full engineering loop:
geometric and kinematic modeling, sensor uncertainty, supervisor-based rules,
international competition, and user feedback. Removing exact position data and
using noisy, limited-range sensors is its strongest design lesson: it turns a
physical constraint into a multi-agent collaboration incentive. Simulation
also lowers the cost barrier to educational robotics, while its sim-to-real
gaps must remain explicit. A useful model need not be fully faithful, but its
simplifications must be known and bounded. A free, cross-platform environment that needs no hardware is directly
applicable in the Dominican Republic, where the cost of the robots is the main barrier.

Next steps for the local example are optional collision boundaries, a simple
goal-seeking controller, and sensor/noise experiments. Those additions must be
labeled as new educational simulation features; the documented SoccerSim
measurements remain claims reported by its source.

## References

- Cyberbotics Ltd. (2026). [Webots: Open-source robot simulator](https://cyberbotics.com).
- GIRA (2023). [rcj-soccer-sim: RoboLiga Virtual version of RoboCupJunior soccer simulator](https://github.com/GIRA/rcj-soccer-sim).
- Martins, F. N., Matejov, A., & Šuppa, M. (2022). “Moving robotics competitions virtual: The case study of RoboCupJunior Soccer Simulation (SoccerSim).” *Frontiers in Robotics and AI, 9*, 915322. [doi:10.3389/frobt.2022.915322](https://doi.org/10.3389/frobt.2022.915322).
- Matejov, A., Šuppa, M., Sugiura, H., Martins, F. N., Dankel, M., & Jaiclin, M. (2021). [RCJ Soccer Sim documentation](https://robocupjuniortc.github.io/rcj-soccersim/).
- Michel, O. (2004). “Cyberbotics Ltd. Webots™: Professional mobile robot simulation.” *International Journal of Advanced Robotic Systems, 1*(1), 39–42. [doi:10.5772/5618](https://doi.org/10.5772/5618).
- Open Roberta (2026). [Open Roberta Lab](https://lab.open-roberta.org), Fraunhofer IAIS.
- Pérez, E. (2021, February 13). [Tutorial 6: Four-wheel robot | Webots](https://www.youtube.com/watch?v=4Q7-1Gg4zLY) [Video]. YouTube.
- RoboCupJunior Soccer Technical Committee (2021). [RoboCupJunior Soccer Simulation Rules](https://robocupjuniortc.github.io/soccer-rules-simulation/rules.html).
- RoboCupJunior Technical Committee (2021). [rcj-soccersim repository](https://github.com/RoboCupJuniorTC/rcj-soccersim).
- RoboLiga Virtual (2023, July 28). [RoboLiga Virtual 2023 — Robot Soccer in Webots R2023a](https://www.youtube.com/watch?v=2mApsVk3mqA) [Video]. YouTube.
- RoboLiga Virtual (2026). [Latin American Sumo, Robot Soccer, and Rescue championship](https://virtual.roboliga.ar/).

## License

No license was supplied with the original research document. The included
simulation code is provided for educational use within this repository; its
reuse terms should be clarified before external redistribution.
