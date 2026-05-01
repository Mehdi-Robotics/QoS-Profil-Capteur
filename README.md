# QoS Profil Capteur — ROS2

Configuration et utilisation des profils QoS adaptés à :
- Un **subscriber LiDAR haute fréquence** : `BEST_EFFORT` + `KEEP_LAST depth=1`
- Un **publisher de commandes critiques** : `RELIABLE` + `KEEP_LAST depth=10`

Un publisher LiDAR simulé (`fake_lidar_publisher`) est inclus pour tester sans matériel réel.

## Prérequis

- ROS2 Jazzy
- Packages : `rclpy`, `sensor_msgs`, `geometry_msgs`

## Structure

```
src/
└── qos_sensor_profiles/
    └── qos_sensor_profiles/
        ├── lidar_subscriber.py      # Subscriber LiDAR (BEST_EFFORT)
        ├── command_publisher.py     # Publisher commandes (RELIABLE)
        └── fake_lidar_publisher.py  # Simulateur LiDAR pour les tests
```

## Installation et build

```bash
source /opt/ros/jazzy/setup.bash

git clone https://github.com/Mehdi-Robotics/QoS-Profil-Capteur.git
cd QoS-Profil-Capteur

colcon build
source install/setup.bash
```

## Lancement

### Test 1 — LiDAR subscriber + simulateur

**Terminal 1 — publisher LiDAR simulé (20 Hz) :**
```bash
source install/setup.bash
ros2 run qos_sensor_profiles fake_lidar_publisher
```

**Terminal 2 — subscriber LiDAR :**
```bash
source install/setup.bash
ros2 run qos_sensor_profiles lidar_subscriber
```

### Test 2 — Publisher de commandes critiques

```bash
source install/setup.bash
ros2 run qos_sensor_profiles command_publisher
```

Vérifier les messages publiés sur `/cmd_vel` :
```bash
ros2 topic echo /cmd_vel
```

## Comportement attendu

**LiDAR subscriber :**
```
[lidar_subscriber] LiDAR subscriber démarré (QoS: BEST_EFFORT | KEEP_LAST depth=1 | VOLATILE)
[lidar_subscriber] Scan reçu — 360 rayons, distance min valide: 1.00 m
[lidar_subscriber] Scan reçu — 360 rayons, distance min valide: 1.03 m
...
```

**Command publisher :**
```
[command_publisher] Command publisher démarré (QoS: RELIABLE | KEEP_LAST depth=10 | VOLATILE)
[command_publisher] Commande publiée 10 fois — linear.x=0.5
[command_publisher] Commande publiée 20 fois — linear.x=0.5
...
```

## Justification des profils QoS

| Nœud | Reliability | History | Depth | Raison |
|---|---|---|---|---|
| LiDAR subscriber | BEST_EFFORT | KEEP_LAST | 1 | Haute fréquence — on veut la donnée la plus récente, les paquets perdus sont acceptables |
| Command publisher | RELIABLE | KEEP_LAST | 10 | Commandes critiques — chaque message DOIT être reçu, retransmission automatique |
