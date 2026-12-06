# SLON Signs – Public Catalog

Owner: SLON Signs (Enseignes SLON Signs), GitHub organization slon-signs.
Live site: https://slon-signs.github.io/catalog/ (the public one is shown on https://www.slonsigns.com/catalog).

## Data

The catalog reads ONE file: https://slon-signs.github.io/catalog/data/products.csv
(repo slon-signs/catalog: gh-pages/data/products.csv, copy in master/public/data/products.csv).
Photos: products-img/CODE.png (gh-pages and master/public/products-img).

Public columns only: Product Code, Name, Category, Description, Picture, Installation, Type, Status.
Never upload costs, materials, machines, notes, quote specs, costing links or Drive links – GitHub keeps history, so anything uploaded stays public.

## Updates

Only Constantin decides catalog updates. Claude or GPT does the work and logs every update in the SLON and Constantin Journal Log.
A mirror of the published file and photos is kept in Google Drive: Z8100-SLON Public Website Data / 01_GitHub_Catalog_Mirror.

## Building the app

React (Create React App). npm install, npm start (local), npm run build. The build output is served from the gh-pages branch.
The original code came from an outside developer template; this repo no longer depends on any outside service.
