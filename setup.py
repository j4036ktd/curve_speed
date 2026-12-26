from setuptools import setup

package_name = 'curve_speed'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml', 'LICENSE']),
        ('share/' + package_name + '/launch', ['launch/curve_speed.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='j4036ktd',
    maintainer_email='241579697+j4036ktd@users.noreply.github.com',
    description='Warns when a car is too fast for a curve.',
    license='BSD-3-Clause',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'curve_checker = curve_speed.curve_checker:main',
            'car_sender = curve_speed.car_sender:main',
        ],
    },
)
