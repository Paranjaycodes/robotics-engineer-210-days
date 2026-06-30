from setuptools import find_packages, setup

package_name = 'prime_bot'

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
    maintainer='s',
    maintainer_email='knbparanjay@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'hello_robot = prime_bot.hello_robot:main',
            'battery_publisher = prime_bot.battery_publisher:main',
            'battery_subscriber = prime_bot.battery_subscriber:main',
        ],
    },
)
