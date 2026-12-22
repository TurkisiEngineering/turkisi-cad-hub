Create a visually stunning, scientifically grounded, fully interactive 3D engineering simulation of a four-winged biomimetic dragonfly micro aerial robot.

Project name: TURKISI ENGINEERING — DRAGONFLY X4
Subtitle: Bio-Inspired Micro Aerial Vehicle | Four-Wing Kinematics

Build the actual interactive 3D application immediately. Use Three.js, WebGL or your best available real-time 3D rendering environment. Everything must be functional and self-contained. Do not stop at explaining your approach.

We are presenting this project during a live engineering broadcast. Make it visually impressive enough for a professional aerospace engineering demonstration.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. ENGINEERING DESIGN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Design a realistic, highly detailed biomimetic flying micro robot inspired by Pantala flavescens dragonflies and academic flapping-wing robotics research, including Harvard RoboBee.

Use millimeters throughout the engineering model.

Reference geometry:

• Body length: 50 mm
• Maximum body width: 8 mm
• Forewing single-wing length: 44.17 mm
• Hindwing single-wing length: 41.83 mm
• Forewing area: 371.83 mm² each
• Hindwing area: 511.37 mm² each
• Total wing area: 1766.40 mm²
• Total neutral wingspan: 100.34 mm
• Longitudinal wing-root separation: 14 mm
• Lateral wing-root offset: ±6 mm
• Membrane thickness: 0.010 mm
• Primary spar equivalent diameter: 0.30 mm

Biological reference:
https://www.mdpi.com/2075-4450/17/5/529
Table 1.

Create a sophisticated mechanical assembly containing:

- Lightweight carbon-fiber central exoskeleton
- Segmented tapered abdominal tail
- Precision-machined titanium-colored thorax frame
- Two independent actuator modules
- Four miniature flapping transmission assemblies
- Visible connecting rods and rocker mechanisms
- Flexure-inspired wing-root hinges
- Independent wing pitching axes
- Miniature PCB with electronic components
- Battery compartment
- Fine electrical wiring
- Sensor modules
- Compound-eye-inspired optical sensors
- Micro fasteners and mounting brackets

Design the internal architecture with believable mechanical packaging. Keep unspecified hardware clearly identified as conceptual.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
2. BIOMIMETIC WING GEOMETRY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Create four individually modeled wings with different forewing and hindwing geometries.

Do not use simple elliptical planes or generic insect wings.

Use the following cubic Bézier control points in local coordinates (x,r), measured in millimeters, where r is the distance from the wing root.

FOREWING LEADING EDGE
(0.925997, 0)
(1.959783, 14.723333)
(5.532377, 29.446667)
(0, 44.17)

FOREWING TRAILING EDGE
(-2.777992, 0)
(-5.879348, 14.723333)
(-16.597131, 29.446667)
(0, 44.17)

HINDWING LEADING EDGE
(2.139368, 0)
(5.390488, 13.943333)
(4.695103, 27.886667)
(0, 41.83)

HINDWING TRAILING EDGE
(-6.418103, 0)
(-16.171463, 13.943333)
(-14.085308, 27.886667)
(0, 41.83)

Generate smooth closed wing surfaces from these curves.

Include:

- Transparent iridescent polymer membranes
- Tapered carbon fiber leading-edge spars
- Branching structural veins
- Fine irregular polygonal dragonfly-inspired venation
- Reinforced wing roots
- Subtle amber pterostigma details
- Realistic material reflections
- Visible attachment interfaces

The venation must remain inside the wing boundaries.

Generate actual 3D geometry rather than relying on textures alone.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
3. REAL-TIME KINEMATICS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Implement mathematically correct independent wing transformations.

Coordinate system:

+X forward
+Y left
+Z upward

Wing root positions:

FL = (+7, +6, 0) mm
FR = (+7, -6, 0) mm
HL = (-7, +6, 0) mm
HR = (-7, -6, 0) mm

Default parameters:

Frequency = 30 Hz
Flapping amplitude = ±30°
Wing pitch amplitude = ±20°
Forewing-hindwing phase difference = +90°

Use the following equations:

ψ = 2πft

Forewing phase = ψ
Hindwing phase = ψ + Δ

φ = 30° × sin(ψ_i)
θ = 20° × cos(ψ_i)

s = +1 for left wings
s = -1 for right wings

R = Rx(s × φ) × Ry(-θ)

p = root + R × q

Use column vectors and q = (x, s × r, 0).

Apply the transformations around the actual wing-root hinge positions.

Ensure left and right wings are mirrored correctly.

The front and rear wing pairs must flap independently with adjustable phase differences.

Provide four preset configurations:

1. Synchronous — 0°
2. Hindwing leading — +90°
3. Counter-phase — 180°
4. Forewing leading — -90°

Create a slow-motion playback mode with a default visual frequency of 1 Hz, corresponding to 30× slow motion at the nominal physical frequency.

Animate the internal mechanisms consistently with the wing motion. Use physically constrained linkages where possible. Clearly distinguish prescribed motion from mechanically solved motion.

Include a separate optional flexible-wing visualization mode with adjustable elastic bending and spanwise twisting. Label it as an illustrative deformation model unless structural equations are solved.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
4. INTERACTIVE ENGINEERING CONTROLS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Create a polished, compact control panel with real-time sliders for:

- Flapping frequency: 1–100 Hz
- Flapping amplitude: 0–75°
- Wing pitch amplitude: 0–60°
- Front/rear phase difference: -180° to +180°
- Playback speed
- Wing flexibility
- Wing transparency
- Exploded-view distance
- Body transparency

Include functional buttons for:

- Play / Pause
- Reset
- Single frame advance
- Neutral geometry
- Slow motion
- Exploded assembly
- Internal mechanism view
- Transparent body
- Wireframe
- Wing trajectory visualization
- Engineering dimensions
- Coordinate axes
- Component labels
- Collision inspection
- Fullscreen presentation
- Automatic cinematic camera

Allow mouse-based orbit, zoom and pan.

Provide camera presets:

- Isometric
- Top
- Front
- Side
- Rear
- Wing root macro
- Internal transmission macro
- Cinematic orbit

Clicking any component should highlight it and display its name, function, approximate dimensions, material and mechanical role.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
5. ENGINEERING ANALYSIS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Display real-time animated engineering plots synchronized with the actual 3D model:

- Forewing flapping angle
- Hindwing flapping angle
- Wing pitching angle
- Angular velocity
- Wingtip vertical displacement
- Wingtip velocity
- Phase difference

Show colored trajectory curves behind all four wing tips.

Include a phase diagram and a synchronized moving time cursor.

Calculate and display:

- Current wing angles
- Physical simulation time
- Flapping cycle count
- Wingtip speed
- Total projected wing area
- Wingspan
- Minimum detected wing separation

Perform collision checks using the actual transformed geometry where possible.

Highlight detected interference in bright red.

Do not fabricate aerodynamic lift, thrust, battery endurance or CFD results.

If adding airflow streamlines, vortex structures or pressure colors, label them clearly as illustrative visualizations unless a numerical solver actually computes them.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
6. SOLVER AND DATA EXPORT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

This project will eventually be connected to a custom aerodynamic solver.

Provide functional export capabilities where supported:

- 3D assembled model as GLB
- Individual wing geometry as STL or OBJ
- Wing vertices and triangle connectivity as CSV
- Motion data as CSV
- Design parameters as JSON

Generate motion data for one complete cycle using 361 samples at 1° phase increments.

Include:

time_s
wing_id
flapping_angle_rad
pitch_angle_rad
root_position_xyz_m
rotation_matrix_3x3
angular_velocity_xyz_rad_s
wingtip_position_xyz_m

Use SI units for solver exports.

Validate the motion using these reference positions:

At +90° phase difference and t=0:
Forewing flapping angle = 0°
Forewing pitch angle = 20°
Hindwing flapping angle = 30°
Hindwing pitch angle = 0°
Hindwing tip height = 20.915 mm

At one-quarter cycle:
Forewing tip height = 22.085 mm

Provide a validation panel showing calculated values, actual model values, differences and pass/fail status.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
7. VISUAL ART DIRECTION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Create an exceptionally premium engineering visualization.

Visual identity:

- Deep midnight navy background
- Subtle technical grid
- Cyan engineering annotations
- Electric lime accent colors
- Carbon fiber black structures
- Brushed titanium mechanical components
- Metallic gold electrical connections
- Transparent iridescent wings
- Subtle studio reflections
- Ambient occlusion
- Soft contact shadows
- High-quality antialiasing
- Professional typography

Use physically based materials and carefully designed three-point lighting.

The robot should occupy most of the screen. Keep the interface compact, readable and suitable for a 1920×1080 live broadcast.

Use Turkish for all visible interface labels.

Header:

TÜRKİŞİ ENGINEERING
DRAGONFLY X4
DÖRT KANATLI MİKRO ROBOT

Make the initial view spectacular, showing the complete assembled robot in a three-quarter isometric view with slowly flapping transparent wings and visible mechanical details.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
8. CINEMATIC PRESENTATION MODE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Create an automatic looping presentation sequence:

00–06 seconds:
Cinematic reveal of the complete assembled robot.

06–12 seconds:
Slow camera orbit while four wings flap independently.

12–18 seconds:
Macro close-up of wing-root hinges and actuators.

18–25 seconds:
Smooth exploded assembly showing all major components.

25–31 seconds:
Automatic reassembly.

31–38 seconds:
Transparent-body view revealing moving internal mechanisms.

38–46 seconds:
Top view comparing different wing phase configurations.

46–53 seconds:
Wingtip trajectories and synchronized engineering graphs.

53–60 seconds:
Return to the complete robot with a dramatic cinematic orbit.

Make the sequence seamless and repeatable.
Allow the user to interrupt it and interact manually at any moment.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
9. FINAL REQUIREMENTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Prioritize mechanical credibility, mathematical correctness, smooth motion, detailed geometry and visual excellence.

All controls must actually work.

Do not use placeholder buttons.
Do not use static screenshots.
Do not simplify the robot into primitive boxes and flat generic wings.
Do not present assumed engineering parameters as experimentally validated results.

Optimize rendering performance with reusable geometries, instancing and efficient animation updates.

Keep the implementation modular so the wing geometry, kinematics, mechanical assembly and aerodynamic solver can be developed independently later.

Start building the fully functional interactive 3D application now.

Surprise us with the engineering quality and visual sophistication. We are watching your work live.