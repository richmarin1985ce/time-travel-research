// C204 research fixture P01 — preliminary mechanical layout, mm.
// Nonconductive fixture only. No RF enclosure, resonator or power circuit included.
// Export base, two identical carriers, and target tray individually.
part = "assembly"; // [assembly,base,carrier,tray]
$fn=48;
base_x=300; base_y=200; base_t=8;
carrier_x=70; carrier_y=84; carrier_t=6;
// Nominal centers at x +/-70; adjustable +/-20 using slots.
spacing=140;
module slot(len=42,d=4.5,h=12){ hull(){translate([-len/2+d/2,0,0]) cylinder(d=d,h=h,center=true);translate([len/2-d/2,0,0]) cylinder(d=d,h=h,center=true);} }
module base(){difference(){translate([-base_x/2,-base_y/2,0]) cube([base_x,base_y,base_t]);for(s=[-1,1]) for(y=[-30,30])translate([s*spacing/2,y,base_t/2])slot();for(x=[-135,135])for(y=[-85,85])translate([x,y,base_t/2])cylinder(d=4.5,h=base_t+2,center=true);for(x=[-12,12])for(y=[-16,16])translate([x,y,base_t/2])cylinder(d=3.4,h=base_t+2,center=true);}}
module carrier(){difference(){translate([-carrier_x/2,-carrier_y/2,0])cube([carrier_x,carrier_y,carrier_t]);for(y=[-30,30])translate([0,y,carrier_t/2])cylinder(d=4.5,h=carrier_t+2,center=true);for(x=[-20,20])for(y=[-15,15])translate([x,y,carrier_t/2])cylinder(d=3.4,h=carrier_t+2,center=true);}}
module tray(){difference(){translate([-19,-24,0])cube([38,48,5]);translate([-11,-14,2])cube([22,28,4]);for(x=[-12,12])for(y=[-16,16])translate([x,y,2.5])cylinder(d=3.4,h=7,center=true);}}
if(part=="base")base();else if(part=="carrier")carrier();else if(part=="tray")tray();else {base();for(s=[-1,1])translate([s*spacing/2,0,base_t])carrier();translate([0,0,base_t])tray();}
