from setuptools import find_packages, setup

package_name = 'qos_sensor_profiles'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Mehdi-Robotics',
    maintainer_email='mehdi-robotics@users.noreply.github.com',
    description='QoS profils pour LiDAR haute fréquence et commandes critiques — Mini Projet ROS2',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'lidar_subscriber = qos_sensor_profiles.lidar_subscriber:main',
            'command_publisher = qos_sensor_profiles.command_publisher:main',
            'fake_lidar_publisher = qos_sensor_profiles.fake_lidar_publisher:main',
        ],
    },
)
