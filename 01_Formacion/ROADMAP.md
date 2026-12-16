# Roadmap de formación en robótica humanoide y Physical AI

## KNOW-001 — Fases y materiales de formación
Fecha: 2026-12-16. Estado: vigente como ruta formativa de referencia, fijada por petición explícita /fijar. Origen: chat «Ruta de robótica humanoide» (2026-12-11). Relaciones: DEC-001, 01_Formacion/Practicas/README.md. No implica contratación de cursos ni compra de hardware.

Duración orientativa: 18 meses, 10–12 h/semana, 780–936 h; seis proyectos prácticos. Horizonte de consolidación profesional: 2–3 años con experiencia real.

| Fase | Meses | Temario | Proyecto práctico |
|---|---|---|---|
| 1. Fundamentos de robótica avanzada | 1–3 | Cinemática directa/inversa, SO(3), SE(3), cuaterniones, Jacobianos, singularidades, dinámica Lagrange/Newton-Euler, actuadores, sensores, reductores, control y trayectorias | Pierna robótica 6 DoF en Python: modelo cinemático y dinámico, cinemática inversa y seguimiento de trayectorias |
| 2. ROS 2 y simulación | 4–6 | ROS 2, Python, C++, URDF/Xacro, RViz, Gazebo, MuJoCo, MoveIt 2, ros2_control, Linux, Git, Docker | Humanoide simulado con lectura de sensores y control de extremidades mediante ROS 2 |
| 3. Control avanzado y locomoción | 7–9 | PID, LQR, MPC, optimización cuadrática, estimación de estado, fusión sensorial, centro de masas, ZMP, marcha bípeda, whole-body control, fuerza e impedancia | Equilibrio, marcha y respuesta a perturbaciones; comparar control clásico y optimización |
| 4. Physical AI y aprendizaje robótico | 10–12 | PPO, SAC, imitation learning, behavior cloning, domain randomization, sim-to-real, VLA, Diffusion Policy, ACT, datos sintéticos, percepción 3D | Entrenar políticas de locomoción en distintas superficies y manipulación pick-and-place |
| 5. Hardware y transferencia sim-to-real | 13–15 | Calibración, CAN, EtherCAT, teleoperación, tiempo real, sistemas embebidos, latencia, energía, diagnóstico y seguridad | Desplegar política de manipulación en robot físico y medir éxito, repetibilidad, latencia y brecha simulación-real |
| 6. Integración industrial | 16–18 | PLC, OPC UA, gemelos digitales, OpenUSD, seguridad, FMEA, ROI/TCO, ergonomía, Edge AI y monitorización | Demostración de humanoide en fábrica: percepción, desplazamiento, manipulación, arquitectura, riesgos, métricas y viabilidad |

Cada fase: 130–156 horas orientativas. Priorizar práctica y evidencias reproducibles.

## Materiales por fase
- Fase 1: [Modern Robotics — Northwestern/Coursera](https://www.coursera.org/specializations/modernrobotics), [libro y material oficial](https://modernrobotics.org/), [Robot Dynamics — ETH Zürich](https://rsl.ethz.ch/education-students/lectures/robotdynamics.html).
- Fase 2: [The Construct Robotics Developer Masterclass](https://www.theconstruct.ai/robotics-developer-masterclass-es/), [documentación ROS 2](https://docs.ros.org/).
- Fase 3: [MIT Underactuated Robotics](https://ocw.mit.edu/courses/6-832-underactuated-robotics-spring-2022/), [libro online de Russ Tedrake](https://underactuated.mit.edu/), ETH Robot Dynamics.
- Fase 4: [NVIDIA Isaac Lab](https://developer.nvidia.com/isaac/lab), Isaac Sim y GR00T, [NVIDIA Physical AI](https://docs.nvidia.com/learning/physical-ai/), [Hugging Face Robotics Course](https://huggingface.co/learn/robotics-course/en/unit0/1), [LeRobot](https://huggingface.co/docs/lerobot/main/es/index).
- Fase 5: LeRobot SO-101 como primer hardware; Unitree G1 EDU y PAL Robotics TALOS como referencias avanzadas. Priorizar acceso a laboratorios frente a compra inicial de humanoide completo.
- Fase 6: formación en seguridad robótica y funcional, OpenUSD, automatización e integración industrial.

## Formación complementaria y credenciales candidatas
- [Humanoid Robotics Masterclass](https://www.theconstruct.ai/humanoid-robotics-masterclass/), [Humanoid Robot Reinforcement Learning Bootcamp](https://www.theconstruct.ai/humanoid-robot-reinforcement-learning-training/), [Physical AI Robotics Masterclass](https://www.theconstruct.ai/physical-ai-for-robotics-masterclass/) — The Construct.
- [Máster universitario en Robótica y Automatización — UC3M](https://www.uc3m.es/master/robotica) y [Real World Robotics — ETH](https://real-world-robotics.ethz.ch/) como alternativas académicas.
- Orden orientativo de credenciales: Modern Robotics (mes 3), ROS 2 (mes 6), Humanoid Masterclass (meses 9–12), NVIDIA Physical AI (mes 12), [NVIDIA OpenUSD Associate y Professional](https://www.nvidia.com/en-eu/learn/certification/) (meses 14 y 18), seguridad robótica (mes 18).
- Distinguir certificados de curso, certificaciones por examen y títulos oficiales. Disponibilidad, precios, requisitos y ediciones pendientes de verificación antes de matricularse.

## Biblioteca
1. Lynch y Park, Modern Robotics: Mechanics, Planning, and Control.
2. Kajita et al., Introduction to Humanoid Robotics.
3. Siciliano y Khatib, Springer Handbook of Robotics.
4. Sutton y Barto, Reinforcement Learning: An Introduction ([libro](http://incompleteideas.net/book/the-book-2nd.html)).
5. Siciliano et al., Robotics: Modelling, Planning and Control.
6. Thrun, Burgard y Fox, Probabilistic Robotics.

## Evidencias y seguimiento
Portfolio de seis proyectos, código reproducible, resultados cuantitativos y documentación. Referencias científicas: IEEE Humanoids, ICRA, IROS, CoRL, RSS y NVIDIA GTC. El tracker de prácticas y su progreso se gestionan por separado; no se modifican en esta fijación.
