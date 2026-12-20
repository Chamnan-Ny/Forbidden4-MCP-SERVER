# Mr. Radar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5181E51A7E5DDDE1`
> Repository: pwning/public-writeup
> Original path: hackasat2021/mr-radar/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2021/mr-radar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hackasat 2021
**Difficulty:** 

## Description

Given the radar pulse returns of a satellite, determine its orbital parameters (assume two-body dynamics). Each pulse has been provided as: t, timestamp (UTC) az, azimuth (degrees) +/- 0.001 deg el, elevation (degrees) +/- 0.001 deg r, range (km) +/- 0.1 km The radar is located at Kwajalein, 8.7256 deg latitude, 167.715 deg longitude, 35m altitude. Estimate the satellite's orbit by providing the following parameters: a, semi-major axis (km) e, eccentricity (dimensionless) i, inclination (degrees) Ω, RAAN (degrees) ω, argument of perigee (degrees) υ, true anomaly (degrees) at the time of the final radar pulse, 2021-06-27-00:09:52.000-UTC Ticket Present this ticket when connecting to the chall

## Concept

Given the radar pulse returns of a satellite, determine its orbital parameters (assume two-body dynamics). Each pulse has been provided as: t, timestamp (UTC) az, azimuth (degrees) +/- 0.001 deg el, elevation (degrees) +/- 0.001 deg r, range (km) +/- 0.1 km The radar is located at Kwajalein, 8.7256 deg latitude, 167.715 deg longitude, 35m altitude. Estimate the satellite's orbit by providing the following parameters: a, semi-major axis (km) e, eccentricity (dimensionless) i, inclination (degrees) Ω, RAAN (degrees) ω, argument of perigee (degrees) υ, true anomaly (degrees) at the time of the final radar pulse, 2021-06-27-00:09:52.000-UTC Ticket Present this ticket when connecting to the chall

## Objective

Reproduce the documented solution for Mr. Radar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)
- Position

## Tools

netcat, python, file

## Phases

### exploitation: Solution

The provided radar_data.txt file has 100 of the pulses mentioned in the prompt, each one second apart. Connecting to the server and providing the ticket gives no new information, but it does have a lovely banner: One of the previous challenges in this category was to derive the orbital elements from the position and velocity of a spacecraft at a given time. There are many off-the-shelf tools that can do this, one of which is the OrbitalPy package: Before the same tool can be applied to *this* pr

Documented artifact:
time az(deg) el(deg) range(km)
2021-06-27-00:08:12.000-UTC	232.1248732	4.608410995	5561.036162
2021-06-27-00:08:13.000-UTC	232.1207825	4.687512746	5558.256788
2021-06-27-00:08:14.000-UTC	232.1161302	4.765942656	5555.508003
2021-06-27-00:08:15.000-UTC	232.1132568	4.843875409	5552.630467
...

### exploitation: Solution (command 2)

The provided radar_data.txt file has 100 of the pulses mentioned in the prompt, each one second apart. Connecting to the server and providing the ticket gives no new information, but it does have a lovely banner: One of the previous challenges in this category was to derive the orbital elements from the position and velocity of a spacecraft at a given time. There are many off-the-shelf tools that can do this, one of which is the OrbitalPy package: Before the same tool can be applied to *this* pr

Documented artifact:
RADAR
                           CHALLENGE

                      +o+
                   o    .
               o         .
            o             .
          o                .r
        o                   .
      o                      .
    o                         .
   o                           . az,el
  o                  ...........A......
 o      .................          ............
   .......                                    ...........
.....                                                    .....

Welcome to the Radar Challenge!
Given the radar pulse returns of a satellite, determine its orbital parameters (assume two-body dynamics).
Each pulse has been provided as:
   t,  timestamp (UTC)
   az, azimuth (degrees) +/- 0.001 deg
   el, elevation (degrees) +/- 0.001 deg
   r,  range (km) +/- 0.1 km
The radar is located at Kwajalein, 8.7256 deg latitude, 167.715 deg longitude, 35m altitude.

Estimate the satellite's orbit by providing the followin

### exploitation: Solution (command 3)

The provided radar_data.txt file has 100 of the pulses mentioned in the prompt, each one second apart. Connecting to the server and providing the ticket gives no new information, but it does have a lovely banner: One of the previous challenges in this category was to derive the orbital elements from the position and velocity of a spacecraft at a given time. There are many off-the-shelf tools that can do this, one of which is the OrbitalPy package: Before the same tool can be applied to *this* pr

Documented artifact:
>>> orbit = orbital.KeplerianElements.from_state_vector(position, velocity, orbital.earth, ref_epoch)
>>> print(orbit)
KeplerianElements:
    Semimajor axis (a)                           =  24732.886 km
    Eccentricity (e)                             =      0.706807
    Inclination (i)                              =      0.1 deg
    Right ascension of the ascending node (raan) =     90.2 deg
    Argument of perigee (arg_pe)                 =    226.6 deg
    Mean anomaly at reference epoch (M0)         =     16.5 deg
    Period (T)                                   = 10:45:09.999830
    Reference epoch (ref_epoch)                  = 2021-06-26 19:20:00
        Mean anomaly (M)                         =     16.5 deg
        Time (t)                                 = 0:00:00
        Epoch (epoch)                            = 2021-06-26 19:20:00

### analysis: Position

Knowing the azimuth, elevation, and range (AER) of the satellite from the perspective of an observer in Kwajalein along with the location of the observer is enough to convert between AER and ECI coordinates. The Pymap3d package provides several coordinate conversions, including aer2eci(): Feeding the last line of radar_data.txt into this converter gives the correct position in the proper coordinate system for OrbitalPy.

Documented artifact:
x, y, z = pymap3d.aer2eci(azimuth, elevation, range * 1000, latitude, longitude, altitude, time, deg=True)

### analysis: Velocity

Velocity is the other half of the puzzle. Getting an accurate velocity with the data provided is not as simple as it might seem. Our initial, naive strategy was to estimate it by taking the difference of two positions. The issue is that the resulting velocity occurs at some unknown point between the two positions. Without having more granular data or more information about the orbit, a good estimate of instantaneous velocity is hard to determine. This graphic highlights the variance in the orbit

Documented artifact:
initial_velocity, terminal_velocity = pytwobodyorbit.lambert(initial_pos, final_pos, flight_time, earth_mu)

### analysis: Final Orbit

With the final AER coordinates converted to ECI and the terminal velocity from the Lambert function, we now have everything we need to get the orbital elements.

Documented artifact:
>>> orbit = orbital.KeplerianElements.from_state_vector(final_pos, terminal_velocity, orbital.earth, ref_epoch)
>>> print(orbit)
KeplerianElements:
    Semimajor axis (a)                           =  22998.794 km
    Eccentricity (e)                             =      0.699924
    Inclination (i)                              =     34.0 deg
    Right ascension of the ascending node (raan) =     78.0 deg
    Argument of perigee (arg_pe)                 =    270.0 deg
    Mean anomaly at reference epoch (M0)         =     10.2 deg
    Period (T)                                   = 9:38:31.115455
    Reference epoch (ref_epoch)                  = 2021-06-27 00:09:52
        Mean anomaly (M)                         =     10.2 deg
        Time (t)                                 = 0:00:00
        Epoch (epoch)                            = 2021-06-27 00:09:52
>> print(math.degrees(orbit.f)) # true anomaly
66.3620935130588

### analysis: Final Orbit (command 2)

With the final AER coordinates converted to ECI and the terminal velocity from the Lambert function, we now have everything we need to get the orbital elements.

Documented artifact:
You got it! Here's your flag:
<REDACTED_FLAG>

## Source

- Repository: `pwning/public-writeup`
- Path: `hackasat2021/mr-radar/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2021/mr-radar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
