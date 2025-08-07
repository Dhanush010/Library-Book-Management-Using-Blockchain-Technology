from solcx import compile_source, install_solc
from web3 import Web3
import datetime
install_solc()
con_instance=""
w3=Web3(Web3.HTTPProvider('HTTP://127.0.0.1:7545'))
LibraryManagement=""
a=""
tx_recipt=""
def compile():
    global LibraryManagement
    global a
    compiled_sol = compile_source(
        '''
        
//SPDX-License-Identifier: MIT

pragma solidity ^0.8.15;

contract LibraryManagement {

    struct book
    {
        string author;
        uint edition;
        string bookname;
        string publication;
    }

    struct student
    {
        uint dept_id;
        uint fine_to_be_paid;
        uint no_of_book_lend;
    }

    mapping(uint => student) public students;

    uint [] stuids;
    
    mapping (uint => book) public books;

    struct lending_book
    {
        uint studentid;
    uint deptid;
    uint bookid;
    uint timestamp;
    }

    address Institution;
    address LibraryManager;

    constructor()
    {
        Institution=msg.sender;
    }

    function reg_lm(address s) public onlybyinsti(msg.sender)
    {
        LibraryManager=s;
    }

     modifier onlybyinsti(address d)
    {
        require(d==Institution);
        _;
    }

    modifier onlybylm(address d)
    {
        require(d==LibraryManager);
        _;
    }

    modifier nooflends(uint k)
    {
        require(k<3);
        _;
    }

    function register_new_student(uint sid,uint did) public onlybyinsti(msg.sender)
    {
        stuids.push(sid);
        students[sid].dept_id=did;
        students[sid].fine_to_be_paid=0;
        students[sid].no_of_book_lend=0;
    }

    mapping (uint => lending_book) public lendedbook;

    struct return_book
    {
        uint lend_id;
        uint stu_id;
        uint deptid;
        uint bookid;
        uint damage;
        uint timestamp;
        uint fine;
    }

    mapping (uint => return_book) public returnedBooks;

    uint book_id=1;
    uint lender_id=0;
    uint return_id=0;

    function registerNewBook(string memory _author,uint _edition,string memory _bookname,string memory _publication) public onlybylm(msg.sender){
        books[book_id].author=_author;
        books[book_id].edition=_edition;
        books[book_id].bookname=_bookname;
        books[book_id].publication=_publication;

        book_id+=1;
    }

    function lending(uint _stuid,uint _deptid,uint _bookid) public onlybylm(msg.sender) nooflends(students[_stuid].no_of_book_lend) valstu(_stuid){
        lender_id+=1;

         lendedbook[lender_id].studentid=_stuid;
   lendedbook[lender_id].deptid=_deptid;
    lendedbook[lender_id].bookid=_bookid;
    lendedbook[lender_id].timestamp=block.timestamp;

    students[_stuid].no_of_book_lend+=1;
}

    modifier valstu(uint id)
    {
        require(valid_student(id)==true);
        _;
    }

    function valid_student(uint j) private returns(bool)
    {
        uint flag=0;
        for(uint i=0;i<stuids.length;i++)
        {
            if(stuids[i]==j)
            {
                flag=1;
                return true;
            }
        }

        if (flag==0)
        {
            return false;
        }
    }

    function returnBook(uint lid,uint _stuid,uint _deptid,uint _bookid,uint _damage) public valstu(_stuid){
        return_id+=1;

        returnedBooks[return_id].lend_id=lid;
        returnedBooks[return_id].stu_id=_stuid;
        returnedBooks[return_id].deptid=_deptid;
        returnedBooks[return_id].bookid=_bookid;
        returnedBooks[return_id].damage=_damage;
        returnedBooks[return_id].timestamp=block.timestamp;

        uint f=callFine(returnedBooks[return_id].damage,returnedBooks[return_id].timestamp,returnedBooks[return_id].lend_id);
        returnedBooks[return_id].fine=f;

        students[_stuid].no_of_book_lend-=1;
        students[_stuid].fine_to_be_paid+=f;
    }

    function callFine(uint _damage,uint ts,uint h) private view returns(uint){

        uint fine=0;

        if (_damage==1){
            fine+=100;
        }

        if(ts>lendedbook[h].timestamp+10 seconds){
            fine+=200;
        }

        return fine;

    }

}

        ''',
        output_values=['abi', 'bin']
    )

    contract_id,contract_interface=compiled_sol.popitem()
    a=contract_interface['abi']
    b=contract_interface['bin']
    print(a)
    print(b)
    LibraryManagement=w3.eth.contract(abi=a,bytecode=b)
non=w3.eth.get_transaction_count("0xB0334333db0D86515F7682Fe8cAB35B5F79eD26F")
def cons():
    #global LibraryManagement
    global tx_recipt
    tx=LibraryManagement.constructor().build_transaction(
    {
        "gasPrice":w3.eth.gas_price,
        'from':"0xB0334333db0D86515F7682Fe8cAB35B5F79eD26F",
         'nonce':w3.eth.get_transaction_count("0xB0334333db0D86515F7682Fe8cAB35B5F79eD26F")
    })
    p="0x1ea3dd79b56239e0a6704e597f8eda60445fadea8ae4af3cafb834e30d9df61e"
    signed_tx=w3.eth.account.sign_transaction(tx,private_key=p)
    tx_hash=w3.eth.send_raw_transaction(signed_tx.rawTransaction)
    tx_recipt=w3.eth.wait_for_transaction_receipt(tx_hash)
def create_inst():
    global con_instance
    print(tx_recipt.contractAddress)
    print(a)
    con_instance=w3.eth.contract(address=tx_recipt.contractAddress,abi=a)
owner_add="0xB0334333db0D86515F7682Fe8cAB35B5F79eD26F"
p_owner="0x1ea3dd79b56239e0a6704e597f8eda60445fadea8ae4af3cafb834e30d9df61e"
def register_new_book(author,edition,bookname,publication):
    tx = con_instance.functions.registerNewBook(author,edition,bookname,publication).build_transaction(
        {
            "gasPrice": w3.eth.gas_price,
            "from": '0x7Ce794Ab1545c349cbF13792c9b3Fd8353640ccF',
            'nonce': w3.eth.get_transaction_count('0x7Ce794Ab1545c349cbF13792c9b3Fd8353640ccF')

        })
    signed_tx = w3.eth.account.sign_transaction(tx, private_key='0xb976f0ab4133db924362736a0c367c27b64d9e4a5db6765f4a18137f6e8d4234')
    tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)


def reg_student(sid,did):
    tx = con_instance.functions.register_new_student(sid,did).build_transaction(
        {
            "gasPrice": w3.eth.gas_price,
            "from": owner_add,
            "nonce": w3.eth.get_transaction_count(owner_add)
        })
    signed_tx = w3.eth.account.sign_transaction(tx, private_key=p_owner)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)


def lend_book(sid,dept_id,book_id):
    tx = con_instance.functions.lending(sid,dept_id,book_id).build_transaction(
        {
            "gasPrice": w3.eth.gas_price,
            "from": '0x7Ce794Ab1545c349cbF13792c9b3Fd8353640ccF',
            "nonce": w3.eth.get_transaction_count('0x7Ce794Ab1545c349cbF13792c9b3Fd8353640ccF')
        })
    signed_tx = w3.eth.account.sign_transaction(tx, private_key='0xb976f0ab4133db924362736a0c367c27b64d9e4a5db6765f4a18137f6e8d4234')
    tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)

def returnbook(lid,stuid,dept_id,bookid,damage):
    tx = con_instance.functions.returnBook(lid,stuid,dept_id,bookid,damage).build_transaction(
        {
            "gasPrice": w3.eth.gas_price,
            "from": '0xA4091966C5B62EC66073A2C08b45Ad7DbcA1F60f',
            "nonce": w3.eth.get_transaction_count('0xA4091966C5B62EC66073A2C08b45Ad7DbcA1F60f')
        })
    signed_tx = w3.eth.account.sign_transaction(tx, private_key='0xe5400f44ce99334e834b545e1984e783ad18b417c8fa98969a2e4b514a338823')
    tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)
def register_lm(a):
    tx = con_instance.functions.reg_lm(a).build_transaction(
        {
            "gasPrice": w3.eth.gas_price,
            "from": owner_add,
            "nonce": w3.eth.get_transaction_count(owner_add)
        })
    signed_tx = w3.eth.account.sign_transaction(tx, private_key=p_owner)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)

def retrive_data(i):
    l1=con_instance.functions.returnedBooks(i).call()
    l2=con_instance.functions.books(l1[3]).call()
    date_time = datetime.datetime.fromtimestamp(l1[5])
    d = date_time.strftime("%d/%m/%Y time:  %H:%M:%S")
    res=[]
    res.append(l1[0])
    res.append(l1[1])
    res.append(l1[2])
    res.append(l1[3])
    res.append(l2[2])
    res.append(l2[0])
    res.append(l2[1])
    res.append(l2[3])
    res.append(d)
    res.append(l1[6])
    print(res)
    return res
    


def call_me_first():
    compile()
    #cons()
    #create_inst()
    #register_lm('0x7Ce794Ab1545c349cbF13792c9b3Fd8353640ccF')