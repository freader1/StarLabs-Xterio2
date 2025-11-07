# SOON Token Contract Verification

## Contract Details
- **Contract Address**: `0x1397f6135E45fe16a236C6FFcF86906697a46eD5`
- **Network**: Base
- **Token Name**: SOON
- **Token Symbol**: SOON
- **Decimals**: 18
- **Total Supply**: 10,000,000 SOON tokens

## Hex Data Analysis

The provided hex data represents constructor parameters for the SOON token:

```
00000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e00000000000000000000000000000000000000000000000000000000000000012000000000000000000000000000000000000000000000000000000000084595161401484a000000000000000000000000000000e72d618f7dc7e8abf89aa5ee31c6d7aba092b43c0000000000000000000000000000000000000000000000000000000000000004534f4f4e000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000004534f4f4e00000000000000000000000000000000000000000000000000000000
```

### Parameter Breakdown:

1. **Name Parameter** (offset 0xa0): `"SOON"`
   - Hex: `534f4f4e00000000000000000000000000000000000000000000000000000000`
   - ASCII: SOON

2. **Symbol Parameter** (offset 0xe0): `"SOON"`
   - Hex: `534f4f4e00000000000000000000000000000000000000000000000000000000`
   - ASCII: SOON

3. **Decimals Parameter** (offset 0x120): `18`
   - Standard ERC20 decimal places

4. **Total Supply Parameter**: `0x84595161401484a000000000000000000000000000000000000000000000000`
   - Decimal: 10,000,000 × 10^18 = 10,000,000,000,000,000,000,000,000,000
   - Represents 10 million tokens with 18 decimal places

5. **Initial Owner**: `0xe72d618f7dc7e8abf89aa5ee31c6d7aba092b43c`
   - Address that received the initial token supply

## Constructor Signature

```solidity
constructor(
    string memory _name,        // "SOON"
    string memory _symbol,      // "SOON"
    uint8 _decimals,           // 18
    uint256 _totalSupply,      // 10000000 * 10**18
    address _initialOwner      // 0xe72d618f7dc7e8abf89aa5ee31c6d7aba092b43c
)
```

## Contract Features

The SOON token implements the complete ERC20 standard including:

### Core ERC20 Functions
- `totalSupply()` - Returns total token supply
- `balanceOf(address)` - Returns balance of an account
- `transfer(address, uint256)` - Transfers tokens
- `allowance(address, address)` - Returns spending allowance
- `approve(address, uint256)` - Approves spending
- `transferFrom(address, address, uint256)` - Transfer using allowance

### Additional Features
- `increaseAllowance(address, uint256)` - Safely increase allowance
- `decreaseAllowance(address, uint256)` - Safely decrease allowance
- Built-in overflow protection using Solidity 0.8+ checks
- Gas optimizations with unchecked blocks where safe

### Security Features
- Zero address protection in all critical functions
- Proper allowance management with infinite allowance support
- Revert with descriptive error messages
- Follows ERC20 security best practices

## Verification Steps

1. **Compile the contract** using Solidity ^0.8.0
2. **Verify constructor parameters** match the hex data exactly
3. **Deploy to Base network** with the specified parameters
4. **Verify on Basescan** using the compiled bytecode
5. **Check token properties**:
   - Name: SOON
   - Symbol: SOON  
   - Decimals: 18
   - Total Supply: 10,000,000
   - Initial holder: 0xe72d618f7dc7e8abf89aa5ee31c6d7aba092b43c

## Bytecode Verification

The contract bytecode should match exactly when compiled with:
- Solidity version: ^0.8.0
- Optimizer: Disabled (or same settings as original)
- Constructor parameters: As specified above

## Usage Example

```solidity
// Deploy the contract
SOON token = new SOON(
    "SOON",
    "SOON", 
    18,
    10000000 * 10**18,
    0xe72d618f7dc7e8abf89aa5ee31c6d7aba092b43c
);

// Verify token properties
assert(token.name() == "SOON");
assert(token.symbol() == "SOON");
assert(token.decimals() == 18);
assert(token.totalSupply() == 10000000 * 10**18);
```

This contract is ready for deployment and verification on Basescan.