// Run after importing the three clean JSON files.
const d = db.getSiblingDB('retail_analytics');
d.customers.createIndex({customer_id:1},{unique:true});
d.products.createIndex({product_id:1},{unique:true});
d.orders.createIndex({order_id:1},{unique:true});
d.orders.createIndex({customer_id:1});
d.orders.createIndex({order_date:1});
printjson(d.orders.find({total:{$gt:10000}},{_id:0,order_id:1,total:1}).limit(5).toArray());
printjson(d.orders.find({},{_id:0,order_id:1,total:1}).sort({total:-1,order_id:1}).limit(5).toArray());
printjson(d.orders.countDocuments({'delivery.status':'Delivered'}));
printjson(d.orders.countDocuments({total:{$gt:10000}}));
printjson(d.orders.aggregate([{$group:{_id:'$delivery.status',orders:{$sum:1}}}]).toArray());
printjson(d.orders.aggregate([{$match:{'delivery.status':'Delivered'}},{$group:{_id:null,revenue:{$sum:'$total'}}}]).toArray());
printjson(d.orders.aggregate([{$lookup:{from:'customers',localField:'customer_id',foreignField:'customer_id',as:'customer'}},{$unwind:'$customer'},{$match:{'delivery.status':'Delivered'}},{$group:{_id:'$customer.city',revenue:{$sum:'$total'}}},{$sort:{revenue:-1}}]).toArray());
printjson(d.orders.aggregate([{$match:{'delivery.status':'Delivered'}},{$unwind:'$items'},{$lookup:{from:'products',localField:'items.product_id',foreignField:'product_id',as:'product'}},{$unwind:'$product'},{$group:{_id:'$product.category',revenue:{$sum:{$multiply:['$items.quantity','$items.unit_price']}}}},{$sort:{revenue:-1}}]).toArray());
// Broken references: both counts should be zero.
printjson(d.orders.aggregate([{$lookup:{from:'customers',localField:'customer_id',foreignField:'customer_id',as:'c'}},{$match:{c:{$size:0}}},{$count:'broken'}]).toArray());
printjson(d.orders.aggregate([{$unwind:'$items'},{$lookup:{from:'products',localField:'items.product_id',foreignField:'product_id',as:'p'}},{$match:{p:{$size:0}}},{$count:'broken'}]).toArray());
