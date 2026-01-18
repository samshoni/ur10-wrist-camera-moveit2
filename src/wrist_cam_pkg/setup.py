from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'wrist_cam_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/wrist_cam_pkg']),
        ('share/wrist_cam_pkg', ['package.xml']),
        (os.path.join('share', 'wrist_cam_pkg', 'launch'), glob('launch/*.launch.py')),
    ],

    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='sam',
    maintainer_email='samshoni10@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'wrist_image_pub = wrist_cam_pkg.wrist_image_pub:main',
            'camera_info_pub = wrist_cam_pkg.camera_info_pub:main',
        ],
    },
)
