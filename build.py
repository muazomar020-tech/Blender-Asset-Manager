from zipfile import ZipFile, ZIP_DEFLATED

with ZipFile("BlenderAssetManager.zip", "w", ZIP_DEFLATED) as archive:
    archive.write("asset_manager/__init__.py")
    archive.write("LICENSE", "asset_manager/LICENSE")
