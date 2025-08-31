// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract IdentityManager {
    struct Identity {
        string name;
        string email;
        bool exists;
    }

    mapping(address => Identity) private identities;

    event IdentityCreated(address indexed user, string name, string email);
    event IdentityUpdated(address indexed user, string name, string email);

    function createIdentity(string memory name, string memory email) public {
        require(!identities[msg.sender].exists, "Identity already exists");
        identities[msg.sender] = Identity(name, email, true);
        emit IdentityCreated(msg.sender, name, email);
    }

    function updateIdentity(string memory name, string memory email) public {
        require(identities[msg.sender].exists, "Identity does not exist");
        identities[msg.sender].name = name;
        identities[msg.sender].email = email;
        emit IdentityUpdated(msg.sender, name, email);
    }

    function getIdentity(address user) public view returns (string memory, string memory) {
        require(identities[user].exists, "Identity not found");
        Identity memory id = identities[user];
        return (id.name, id.email);
    }
}
