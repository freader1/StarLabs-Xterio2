// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

import "./SOON.sol";

/**
 * @title SOON Token Deployment Script
 * @dev This script demonstrates how the SOON token was deployed with the exact constructor parameters
 * from the provided hex data
 */
contract SOONDeployer {
    /**
     * @dev Deploys the SOON token with the exact parameters from the hex data
     * Hex data analysis:
     * - Name: "SOON" 
     * - Symbol: "SOON"
     * - Decimals: 18 (standard for ERC20 tokens)
     * - Total Supply: 10,000,000 tokens (0x84595161401484a000000000000000000000000000000000000000000000000)
     * - Initial Owner: 0xe72d618f7dc7e8abf89aa5ee31c6d7aba092b43c
     */
    function deploySOONToken() public returns (SOON) {
        // Constructor parameters extracted from hex data:
        string memory name = "SOON";
        string memory symbol = "SOON";
        uint8 decimals = 18;
        uint256 totalSupply = 10000000 * 10**18; // 10,000,000 tokens with 18 decimals
        address initialOwner = 0xe72d618f7dc7e8abf89aa5ee31c6d7aba092b43c;
        
        return new SOON(name, symbol, decimals, totalSupply, initialOwner);
    }
    
    /**
     * @dev Returns the constructor parameters for verification purposes
     */
    function getConstructorParams() public pure returns (
        string memory name,
        string memory symbol,
        uint8 decimals,
        uint256 totalSupply,
        address initialOwner
    ) {
        name = "SOON";
        symbol = "SOON";
        decimals = 18;
        totalSupply = 10000000 * 10**18;
        initialOwner = 0xe72d618f7dc7e8abf89aa5ee31c6d7aba092b43c;
    }
}