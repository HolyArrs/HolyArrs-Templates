# Making a template

This adds HolyArrs to a platform that isn't listed yet.

1. Fork this repo.
2. Make a folder `templates/<platform>/`, in lowercase, for example `templates/truenas/`.
3. Put the template in it. Use the platform's own format, and keep the same settings as the Unraid one:
   - image `holyarrs/holyarrs:latest`
   - port `6262` for the web page
   - `/config` for the database and settings, on fast local storage
   - `/data` for one folder that holds both downloads and media
   - `PUID`, `PGID` and `UMASK`, if the platform uses them
4. If the template links to itself, use `https://raw.githubusercontent.com/HolyArrs/HolyArrs-Templates/main/templates/<platform>/<file>`.
5. Add your platform's name to `PLATFORMS` in `.github/scripts/readme_list.py`, then run it to update the README list:

   ```sh
   python .github/scripts/readme_list.py
   python .github/scripts/check.py
   ```

6. Install HolyArrs with your template and check the web page opens.
7. Open one pull request for the platform.

Changing the Unraid template works the same way: edit `templates/unraid/holyarrs.xml`, run the two commands and open a pull request.

How it all fits together is in [how templates work](how-templates-work.md).
