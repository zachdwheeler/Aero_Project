from setuptools import find_packages, setup

package_name = 'aero_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='root',
    maintainer_email='root@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'camera_driver = aero_pkg.camera_driver:main',
            'deblur_node = aero_pkg.deblur_node:main',
            'stiching_node = aero_pkg.stiching_node:main',
            'detection_node = aero_pkg.detection_node:main',
            'flight_controller = aero_pkg.flight_controller:main',
            'pathplanner_node = aero_pkg.pathplanner_node:main'
        ],
    },
)
