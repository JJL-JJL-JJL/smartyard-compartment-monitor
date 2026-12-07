from setuptools import setup

setup(
    name='yard_monitor',
    version='0.1.0',
    packages=['yard_monitor'],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/yard_monitor']),
        ('share/yard_monitor', ['package.xml']),
    ],
    install_requires=['setuptools'],
    maintainer='JJL-JJL-JJL',
    maintainer_email='194466606+JJL-JJL-JJL@users.noreply.github.com',
    description='Compartment environment monitoring with ROS 2 Humble',
    license='MIT',
    entry_points={'console_scripts': [
        'sensor = yard_monitor.sensor:main',
        'monitor = yard_monitor.monitor:main',
    ]},
)
