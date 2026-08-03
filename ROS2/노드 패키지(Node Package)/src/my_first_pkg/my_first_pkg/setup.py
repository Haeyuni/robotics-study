from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'my_first_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # 첫 번째 값 = 목적지, 두 번째 값 = 복사할 파일 목록
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='haeyun',
    maintainer_email='haeyun@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'talker = my_first_pkg.talker:main',
            'listener = my_first_pkg.listener:main',
            'battery_pub = my_first_pkg.battery_pub:main',
            'battery_sub = my_first_pkg.battery_sub:main',
            'speed_pub = my_first_pkg.speed_pub:main',
            'speed_sub = my_first_pkg.speed_sub:main',
            'add_server = my_first_pkg.add_server:main',
            'add_client = my_first_pkg.add_client:main',
            'multiply_server = my_first_pkg.multiply_server:main',
            'multiply_client = my_first_pkg.multiply_client:main',
            'greeter = my_first_pkg.greeter:main',
            'counter = my_first_pkg.counter:main',
            'blocking = my_first_pkg.blocking:main',
            'blocking_fixed = my_first_pkg.blocking_fixed:main',
            'count_server = my_first_pkg.count_server:main',
            'count_client = my_first_pkg.count_client:main',
        ],
    },
)
