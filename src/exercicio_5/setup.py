from setuptools import find_packages, setup

package_name = 'exercicio_5'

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
    maintainer_email='augustokallemback@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "robot_news_station = exercicio_5.robot_news_station:main",
            "led_panel = exercicio_5.led_panel:main",
            "battery = exercicio_5.battery:main"
        ],
    },
)
