import os
import json
from flask import jsonify, request, make_response, abort
from . import app

# Load the data
SITE_ROOT = os.path.realpath(os.path.dirname(__file__))
json_url = os.path.join(SITE_ROOT, "data", "pictures.json")
with open(json_url) as f:
    data = json.load(f)

######################################################################
# RETURN HEALTH OF THE APP
######################################################################
@app.route("/health")
def health():
    return jsonify(dict(status="OK")), 200

######################################################################
# COUNT THE NUMBER OF PICTURES
######################################################################
@app.route("/count")
def count():
    """return length of data"""
    if data:
        return jsonify(length=len(data)), 200
    return {"message": "Internal server error"}, 500

######################################################################
# GET ALL PICTURES (Exercise 2)
######################################################################
@app.route("/picture", methods=["GET"])
def get_pictures():
    """Return a list of pictures"""
    return jsonify(data)

######################################################################
# GET A PICTURE BY ID (Exercise 3)
######################################################################
@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    """Return a picture by its ID"""
    # Iterate through the data list to find the picture with the matching id
    for picture in data:
        if picture.get("id") == id:
            return jsonify(picture), 200
            
    # If the loop finishes and no picture is found, return a 404 Not Found error
    return {"message": "Picture not found"}, 404

######################################################################
# POST / CREATE A PICTURE (Exercise 4)
######################################################################
@app.route("/picture", methods=["POST"])
def create_picture():
    """Create a new picture"""
    # Extract the picture data from the request body
    picture = request.get_json()
    
    # Check if a picture with the id already exists
    for item in data:
        if item["id"] == picture["id"]:
            return {"Message": f"picture with id {picture['id']} already present"}, 302
            
    # If the picture does not exist, append it to the data list
    data.append(picture)
    
    # Return the newly created picture and a 201 Created HTTP status
    return jsonify(picture), 201

######################################################################
# PUT / UPDATE A PICTURE (Exercise 5)
######################################################################
@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    """Update an existing picture resource"""
    # Extract the picture data from the request body
    picture_data = request.get_json()

    # Find the picture in the data list
    for picture in data:
        if picture["id"] == id:
            # Update the picture with the incoming request data
            picture.update(picture_data)
            return jsonify(picture), 200

    # If the picture does not exist, return a 404 Not Found error
    return {"message": "picture not found"}, 404

######################################################################
# DELETE A PICTURE (Exercise 6)
######################################################################
@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    """Delete a picture by its ID"""
    # Traverse the data list to find the picture by id
    for picture in data:
        if picture["id"] == id:
            # If the picture exists, delete the item from the list
            data.remove(picture)
            # Return an empty body with a status of 204 (No Content)
            return "", 204

    # If the picture does not exist, send back a status of 404
    return {"message": "picture not found"}, 404